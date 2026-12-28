# Tags and the resolver: `gov tag`

**What it is.** A tag names one thing in the repository: `doc.build-method` is the build method
guide, `doc.build-method#m5-recall-and-reuse` its `## M5` section. A tag is `<ns>.<seg>(.<seg>)*`,
lower-case, at most 64 bytes, and its namespace is a row of `tools/playbook/namespaces.toml`. Twenty-eight
namespaces are registered today, each read from the file that declares its members:

| Namespace | Its members come from |
|---|---|
| `doc` | the charter, each guide under `memory/guides/`, `memory/HYGIENE.md` and `memory/TEMPLATE-SPEC.md`, one section per `##` heading; each `[[document]]` row of `tools/playbook/documents.toml` none of those already names; and each reference page's `registry` tag, such as `doc.reference.kinds`, declared at its row of `tools/playbook/references.toml` |
| `unit` | each `[[unit]]` row of a kit's `instructions.toml` |
| `reader` | `tools/playbook/readers.toml`: `reader.every`, `reader.driver` and `reader.subagent` |
| `practice` | `tools/playbook/practices.toml` |
| `level` | `LEVELS` in `tools/playbook/instruction_units.py` |
| `layer` | each `[[layer]]` row of `tools/playbook/layers.toml` |
| `principle` | `tools/playbook/principles.toml` |
| `kind` | `tools/playbook/kinds.toml` |
| `kit` | the `id` of each `kit.toml` and `*.kit.toml` descriptor |
| `repo` | the units of `.governance/instructions.toml` |
| `step` | each `[[step]]` row's `tag` in the loop definition, the loop kit's `loop.toml`, once that kit lands |
| `item` | each `[[item]]` row's `tag` in the same file |
| `policy` | each `[[key]]` row of `tools/policy/catalogue.toml` whose name is all literal segments, as `policy.<name>` |
| `command` | each `[[command]]` row, `verb` and `run`, of a kit descriptor, as `command.<kit id>.<verb>` |
| `leg` | each row's `tag` in `tools/gate-legs.json`, as `leg.<owner>.<name>`, beside the leg's free-text `name`, which stays the key every file keyed by leg joins on |
| `pack` | each distinct `pack` value of the rows of `tools/gate-legs.json`, as `pack.<word>` |
| `check` | each `[[numbered_check]]` row of a kit descriptor, `id` and `leg`, beside its `[check]` table, as `check.<kit id>.<check id>` |
| `role` | each role file under `tools/roles/agents/`, as `role.<name>`, its front matter's `name`; a unit naming a `role.` tag in its `scope` must agree with that role's `rules`, both ways |
| `field` | each read key of `READ_FAMILIES` in `tools/roles/roles_lib.py`, as `field.<family>.<name>`, and each harness stage key of `tools/roles/workflows.toml`, as `field.stage.<key>` with each capital lower-cased behind a hyphen, `specWriter` as `field.stage.spec-writer` |
| `record` | each `[[record-kind]]` row of `tools/memory-tree/record-kinds.toml`, as `record.<kind>` at its row, so a kind with no record file resolves; beside them each record under `memory/`, `memory/archive/` included, keyed by its id or its file's stem, which defines no tag |
| `section` | each heading of a build record or a spec, as `section.<seg>`: its authored tag, the tag its kind's `sections` table maps its title to, such as `section.goal` for a spec's `## 1. Goal`, or its derived anchor as `memory.legacy-anchors` admits |
| `feature` | each feature-tag anchor in tracked code outside Markdown, as `feature.<seg>`, and each map dossier's header under `memory/map/features/`, as `feature.<stem>`; a selector, so a unit's `scope` may name a `feature` tag, an `instructs` edge to it |
| `class` | each `memory/gotchas/*.md` record whose front matter says `kind: class`, as `class.<name>` |
| `marker` | each `gov:<word>` marker of tracked text, as `marker.<word>`; the words that exist, each with the check that reads it, are the rows of `tools/memory-tree/marker-words.toml`, and `python tools/memory-tree/annotations.py check --only markers` refuses a word outside the memory tree that no row declares, and a row whose word no file carries | <!-- usage: script:tools/memory-tree/annotations.py#check 1cb96e96 --> <!-- usage: script:tools/memory-tree/annotations.py c05705a3 -->
| `hook` | each tracked `*.fragment.json`, as `hook.<name>` at its `name` line; any kit's fragment mints its own, so no layer owns the namespace |
| `point` | each `[[point]]` row of the point registry, `tools/runtime/points.toml`, as its `name`: every extension point registers there once, with its purpose, its contract and its adapters. Each `declares` word of `tools/playbook/layers.toml` is read as a citation of a row, so a layer declaring a point with no row is red |

A namespace whose file declares nothing yet prints as `unarmed`, and nothing in it is graded: `step`
and `item` until the loop definition lands, `command` until a descriptor holds a `[[command]]` row,
`check` until one holds a `[[numbered_check]]` row.
`policy` is graded today. A tag in a namespace no row registers is red. `record` joined with dTotalRecall:
`gov_tag.py show <id>#<tag>` prints one section of a record, `TOOL-dTotalRecall-9#section.goal` that spec's
goal, the same text `gov_record.py show` prints.

A catalogue key whose name carries a placeholder segment, such as `review.<stage>` or `budgets.*`, is
not a tag. Its literal prefix is a family: a citation under it, such as `policy.review.<a stage>`, is
declared when the policy kit's catalogue has a row matching the key, and `check` prints the count on
its `join policy · families` line. The prefix alone is no tag, and what the placeholder stands for is
not checked.

The resolver is `tools/playbook/gov_tag.py`, which stands in for `gov tag`. It reads a derived index,
`<git-common-dir>/gov/index-s<n>.db`, `<n>` the index's format number: one SQLite file per machine
that every worktree shares, built on first use, never committed. A commit re-parses only the files it
changed, and a worktree's uncommitted edits are served to that worktree alone. A newly registered or
edited extractor re-reads the files it reads on the next build, and so does one whose imported helper
module was edited. A new format reads a file of its own name; a file stamped with another format is
rebuilt in place, never deleted, so a session reading it keeps it, printing
`tag-index — rebuilt: schema <old> to <new>`. An older format's file is left behind, unread, until you
delete it. Deleting the file costs one rebuild. The same file holds memory-recall's full-text rows
beside the tags, so a rebuild drops them too and the next recall query extracts them again. It holds the memory legs' rows too: the build index and the id walk the memory-hygiene check runs read each unchanged memory file's parse from it instead of parsing the file again, and each prints a `leg rows:` line naming how many files it read from the index and how many it parsed. Two worktrees whose
extractor code differs keep their rows side by side in the one file, and each is served only the rows
its own extractor code wrote, so switching between them re-parses nothing. To know which rows are still in
use, a build reads each worktree's extractor code with that worktree's own copy of memory-tree. A change in
how a version is worked out starts a file of its own too, as a new format does.
An open that finds an SQL index missing from the file builds it once, under the write lock, printing
`tag-index — building: <names>, once, under the write lock`: seconds on a small file, some minutes on a
large one. `python tools/playbook/gov_tag.py where doc.build-method`, run by hand before the first merge
bar, builds it outside any gate's time limit.
When two commands write the index at once, the second queues behind the first for up to 600 seconds,
longer than a full build, and reuses a tree the first built while it waited instead of building it
again; past that wait it exits 2 saying the index is locked.

## How to use it

- **Find a tag:** `python tools/playbook/gov_tag.py where doc.build-method` prints
  `tags: memory/guides/BUILD-METHOD.md:1`. A positional label works too, through
  `tools/playbook/aliases.toml`: `python tools/playbook/gov_tag.py where "BUILD-METHOD M5"` prints the
  line of `## M5`. <!-- usage: script:tools/playbook/gov_tag.py#where 9a2511d8 -->
- **Read it:** `python tools/playbook/gov_tag.py show doc.build-method#m5-recall-and-reuse` prints the
  section's lines. <!-- usage: script:tools/playbook/gov_tag.py#show 09500daf --> A tag a change record
  retired has no definition, so `show` prints its `retired` row instead and exits 0: kind `retired`, then
  `**Successor:** <value>`, one tag for a rename, the list for a split and `none` for a removal. `where`
  and every resolver still find nothing for it, so a retired tag never resolves as live.
- **See who cites it:** `python tools/playbook/gov_tag.py refs doc.build-method` prints `path:line`
  for every citation, a build record's included. <!-- usage: script:tools/playbook/gov_tag.py#refs c503761e -->
- **Check the tree:** `python tools/playbook/gov_tag.py check` runs the checks below; the `tags` leg
  of the merge bar runs the same command. `--base <rev>` names the revision new text is measured
  against; without it the merge bar's compare base is used. <!-- usage: script:tools/playbook/gov_tag.py#check 5c4c67e4 -->
- **Rebuild, collect, list, plant:** `python tools/playbook/gov_tag.py --rebuild` rebuilds the index
  from nothing; `python tools/playbook/gov_tag.py --gc` deletes the rows of extractor code no live
  worktree carries any more, and the rows of old uncommitted edits a build leaves, printing `tag-index — collected: <n> rows of <m> versions`. It skips a
  worktree that predates the tag registry, one with no `namespaces.toml` on disk or in its last commit,
  printing `tag-index — skipped: worktree <path> predates <kit>/namespaces.toml`, and refuses when any
  other worktree's registry or `.memory-tree.conf` cannot be read, when that worktree's
  memory-tree kit cannot be found or a module its registry names is missing, or when no worktree holds a registry.
  `--gc` also refuses, exit 2 and nothing collected, when its own kit sits outside the repository, as one reached
  through a link to another drive does: that one kit would be read for every worktree, and the others' rows
  would be deleted. Every other command of such a kit answers from rows it builds for itself, which hold none of the
  kit's own files; no kit inside the repository is served them, and its `--gc` deletes them, as does a build
  there that adds an extractor version and collects a dead one. You seldom need `--gc` for old extractor code:
  the first command after that code changes also deletes the rows no live worktree uses, and says so with the
  same `collected:` line on stderr. Where a worktree cannot be read it prints
  `tag-index — collected nothing: <the reason>` and answers as usual.
  `python tools/playbook/gov_tag.py --list-positional`
  prints one `<path>` TAB `<ref>` row per positional reference, the keys
  `memory/project/positional-refs.txt` keeps as ledger rows; and
  `python tools/playbook/gov_tag.py --fixture --plant scope` runs one planted case in a scratch
  repository. <!-- usage: script:tools/playbook/gov_tag.py 6cb6638a -->

Every command takes `--json` for machine output, the index's only JSON.

## What a citation is

A citation is the whole text of a backticked span, or of a bracketed span, in a tracked Markdown
file, outside code fences, that is a tag of a registered namespace: `` `doc.build-method` `` or
`[doc.hygiene#rules]`. Nothing in a `.py`, `.sh`, `.js`, `.toml` or `.json` file is one, save a
`declares` word of the layer register, which the `point` namespace reads as a citation. To write a
tag-shaped word that is not a citation, quote it another way, with doubled backticks for example.

## What `check` reds

`check` grades the citations outside `memory/builds/`, where frozen records and unbuilt specs sit:

- **unresolved** — a citation that names no row, such as `` `doc.no-such-doc` `` in a guide.
- **retired** — new text citing a retired tag, as `tags.retired-cites` says; and a retired name
  minted again, under every value.
- **bare** — a bare name, a tag less its namespace, as `tags.bare-refs` says.
- **owned** — a tag minted in a core layer's namespace by a kit whose layer is optional or an
  expansion.
- **shape** — a defined tag, or a value a unit's `scope` selects, in an unregistered namespace, with a
  segment outside `[a-z0-9][a-z0-9-]*`, longer than 64 bytes before any `#`, or with a name of two or more segments
  whose first is itself a namespace word, such as `` `practice.repo.x` ``. A one-segment name may be a
  namespace word, as the `item` kind's is.
- **join** — a citation that is no member of its namespace, such as `` `layer.nowhere` ``; and a
  `reader` or `practice` member no unit selects, once some unit's `scope` names a tag of its namespace.
  Until then the namespace prints `selects · unarmed`. A unit scoped `reader.every` is selected by
  every reader, since it is in the set every reader loads. A describing namespace's unused members are
  listed, never red.
- **purpose** — a namespace row whose `purpose-source` a member lacks; a chain registry row naming no
  build of the design view, a design build with no row, and a row with no `purpose` for a build v2's
  `[chain]` did not name at the baseline. A row whose `owner` the chain registry does not hold is
  printed `tags: purpose · owner '<owner>' · unarmed: no build of <chain registry>, <n> namespace row(s)
  not graded for it` and is never red; at a repository that installed the kit, which holds no chain
  registry of its own, that is every owner. See "Where a purpose is read" below.
- **positional** — a positional reference the list `memory/project/positional-refs.txt` does not
  hold, or a row the tree no longer cites, save one for a saved prompt log (below); an absent list is red, and so is a
  `git grep` that fails, which exits 2 with git's words. The list is a ledger population,
  `positional-refs`: a header line naming it, then one row per reference, its key fields (the citing
  path and the reference) then the count, the SHA it was seeded at and its disposition, TAB-separated.
  A reference ending in a line number is kept as written. A list a newly installed repository is given holds
  the header and an `# unarmed` line, no row. The producer list `positional-producers.txt` beside it
  holds its rows the same way, keyed by path and line text; a hit is kept there through
  `python tools/memory-tree/ratchet.py widen positional-producers`, whose widen record holds its reason. <!-- usage: script:tools/memory-tree/ratchet.py#widen 1c6a8748 -->
  The writing practice's `unpinned-facts.txt` (keyed by path and fact) and the render gate's
  `instructions-legacy.txt` (keyed by path), both under `memory/project/`, are ledger rows too. Where the list's folder,
  `<MEMORY_ROOT>/project/`, is absent too, as at a repository with no memory tree adopted, the arm
  prints `tags: positional · unarmed: <MEMORY_ROOT>/project is absent, so no memory tree is adopted
  here` and is never red. A saved prompt log (a Markdown file directly under a build's `prompts/` folder that
  carries its own `gov:handoff` marker) cannot be edited once it is sent, so nothing in it is graded: no
  line citation, section citation, pinned line or symbol citation, and no unpinned figure. The summary
  counts `saved prompt logs passed over`. The other files of that folder, such as a brief or a file that only
  quotes a marker inside a fence, are graded as any record is. A row the list already holds for a log prints
  `positional — listed log: <path> <ref> is in a saved prompt log, which no pin check grades`. It is not red
  and not counted as stale, and the positional check's `shrink` verb drops the row. The check tells a log by
  its place and its marker, not by who wrote it. A repository that holds a log and no roles kit is refused, exit 2.
  To check your own files before you commit, name them: `python tools/playbook/positional.py check <file>...` <!-- usage: script:tools/playbook/positional.py#check c4964c7b -->
  reads those files alone, a file git does not track yet too, and prints for them what the whole run prints.
  A name that is no file git lists, a directory or an ignored file, exits 2.
  `python tools/playbook/writing_practice.py check pinned-facts <file>...` <!-- usage: script:tools/playbook/writing_practice.py#check 6b7b6154 -->
  does the same for unpinned figures.
  A run over a named file does not see a citation in another file that your change breaks, such as one of a symbol you renamed: the whole run does.
- **unclosed fence** — a Markdown file that opens a code fence and never closes it, printed as
  `<path>:<line> · unclosed fence ·` at the line the fence opens. Every line after it is inside the
  fence, so a citation there goes unread; close the fence. Under `memory/builds/` the file is a frozen
  record, so it is printed as `tags: unclosed fence, frozen record, printed` and never red.

A backticked span that is the file name of a tracked file, such as `` `kit.toml` ``, is a file name,
not a citation: it is counted as `<n> file names not graded` and never red. The same span with no such
file tracked is red as unresolved.

Where the lexicon kit is installed, `check` also hands every tag it grades to the lexicon's tag-name
check and prints `slot point.instruction.name-check · searched-empty`, or `· filled` with its findings
as reds. Without the lexicon it prints `· not-installed: the shape check stands alone`, and the shape
check decides alone.

Nothing it skips is silent. The summary line counts the citations graded, the unresolved, the
retired cited, the bare references, the citations in build records not graded and the paths outside
Markdown not read, and prints `tags: unarmed <ns> (<n> not graded)` for each empty namespace.

## Where a purpose is read

Every row of `tools/playbook/namespaces.toml` carries two fields the `purpose` arm grades:

- **`owner`** — the chain build that owns the namespace, a `slug` of `memory/project/chain.toml`. An
  owner the registry does not hold is printed `unarmed`, never red.
- **`purpose-source`** — where the namespace's members say what they are for, in one of three forms:

| Form | Example | What is graded |
|---|---|---|
| `<path>` | `tools/govkit/registry.toml` | the path is tracked; no member is graded, and the row prints as path-only |
| `<path>#<field>` | `tools/playbook/readers.toml#why` | every member at a `.toml` path carries the field on its row; a `.py` path assigns it at the top level. A path of any other suffix is red |
| `#<field>` | `#h1` | every member's own file carries it: its TOML row's key, a kit descriptor's top-level key, or for `h1` a Markdown file's first `# ` line outside a code fence |

A source not in the tree yet, or a `#<field>` namespace with no member, prints as
`tags: purpose · pending <ns> · <source>` and is counted, never graded. Once the file lands, its row is
graded with no edit to the registry, and a member lacking the field is red. Either field left empty
stops `check` at once, exit 2, naming the row.

**A hook's and a point's purpose.** A point's is the `purpose` string on its `[[point]]` row of
`tools/runtime/points.toml`, written with the row by the unit that adds the point; `points.py check`
refuses one that is not a string of one line and at most 120 bytes. A hook's is the optional `purpose`
of its `*.fragment.json`: that same string, or `{"pending": "<ask id>"}` while the owner answers an
ask. `settings-merge.py` refuses any other shape and never writes it into `.claude/settings.json`.
`python tools/runtime/purposes.py review` <!-- usage: script:tools/runtime/purposes.py#review 53e2aa03 --> prints, for each
fragment with no `purpose`,
`derived hook.<name> · <sentence> · <script>:<line>` where its script is its own and the script's
header opens `<name> — <sentence>` within 120 bytes, else `none hook.<name> · <what was found>`;
`--write --ask <id>` writes the derived sentences and the pending form on each `none` fragment.

**The chain registry**, `memory/project/chain.toml`, holds one `[[build]]` row per chain build, a
`slug` and a `purpose`:

```toml
[[build]]
slug = "dOrderedCharter"

[[build]]
slug = "dExampleMoved"
purpose = "a build no baseline row names must declare one"
```

Its slugs must match the builds of the design view (`DESIGN_VIEW` in `.memory-tree.conf`) both ways.
A build that v2's `[chain]` named at `DESIGN_BASELINE` may leave `purpose` out until dTotalRecall's
PM-5 unit reviews it, and is counted as awaiting that review; any other row needs one. The summary
prints `<n> registry rows joined to <n> view builds, <n> rows awaiting PM-5's review`. Where the four
`DESIGN_*` keys are blank, as in a project that adopted the kit, `check` prints
`tags: purpose · no chain to read` and grades only the namespace rows.

## Edges: typed relations between tagged things

An edge says how one thing relates to another, by type: `implements`, `tests`, `amends`. The types
form one closed set, the rows of `tools/playbook/edges.toml`. Each type's inverse is derived from its
row and never written: declaring `tests=kit.y` gives `` `kit.y` `` its `tested-by` edge.

In a Markdown file an edge is one line at column 0, outside a code fence, one line per type:

```text
**Edges:** implements=feature.x
**Edges:** tests=kit.y,kit.z
```

A target holds no space, comma or bracket. It is a tag (`` `kit.y` ``), a section (`` `doc.hygiene#rules` ``), a
native id (`PLAY-dOrderedCharter-24`), an id's section (`PLAY-dOrderedCharter-24#goal`), or a tag or
id pinned to a hash (`kit.y@1a2b3c4d`). The set, as `--list` prints it:

| Type | Inverse | From | To | Pin |
|---|---|---|---|---|
| `part-of` | `has-part` | any | any | none |
| `implements` | `implemented-by` | any | `feature`, `spec`, `family-id`, `clause-id` | clause |
| `tests` | `tested-by` | any | any | none |
| `decides` | `decided-by` | `decision` | any, `commit`, `item` | none |
| `instructs` | `instructed-by` | `unit` | `selects` | none |
| `enforces` | `enforced-by` | any | `unit`, `practice` | none |
| `after` | `before` | `build`, `session` | `build`, `session` | none |
| `supersedes` | `superseded-by` | any | any | tag |
| `amends` | `amended-by` | any | any | tag |
| `patches` | `patched-by` | `build` | `build`, `item` | none |
| `owner` | `owns` | any | `build`, `layer` | none |
| `layer` | `in-layer` | `kit` | `layer` | none |
| `cites` | `cited-by` | any | any | none, and derived from the text |
| `serves` | `served-by` | `record`, `work-order`, `commit` | `family-id`, `item`, `build` | none |
| `made-by` | `made` | `commit`, `record` | `act`, `owner` | none |
| `caused-by` | `causes` | `record` | any | clause |
| `follows` | `followed-by` | `act` | `work-order` | none |
| `answers` | `answered-by` | `return`, `answer` | `work-order`, `fork` | none |
| `runs-in` | `hosts` | `act`, `claim`, `commit` | `session` | none |
| `carries` | `carried-by` | `landing` | `family-id`, `commit` | none |
| `carries-clause` | `carried-in` | `family-id` | `clause-id` | clause |
| `pinned-at` | `pinned-by` | `record`, `probe`, `claim` | `commit`, `tree` | none |
| `reads` | `read-by` | `item`, `role` | `kind` | none |
| `writes` | `written-by` | `item`, `role` | `kind` | none |
| `promoted-from` | `promoted-to` | `unit`, `scenario` | any | none, and written by `instructions.edit` alone |
| `found-by` | `found` | `record` | any | none |

`any` is every registered namespace and every native id. `selects` is every namespace whose row in
`namespaces.toml` has `role = "selects"`, so a selector namespace a later build registers is an
`instructs` target without a change to `edges.toml`. A word no row registers yet, such as `session`,
admits nothing until its build registers it, and an id under such a
word is counted `unarmed`.

**Native ids.** An id that is no tag belongs to a native class, one `[[native]]` row of
`namespaces.toml` naming its `owner`, the `pattern` that compiles it and the `resolver` that lists its
members. Three are registered: `family-id`, the `PLAY-dOrderedCharter-24` ids, owner dOrderedCharter,
resolved against the ids a spec defines; `clause-id`, the `cl-dTrueNorth-0001` clause ids, owner
dTrueNorth, resolved against the design view; and `commit`, a commit's full forty-digit sha, owner
dDeclaredLoop, resolved against the commits HEAD reaches, so an abbreviated sha is no member.
`python tools/playbook/gov_tag.py check` prints each
class with its owner and its member count. A class whose owner the chain registry does not hold prints
`tags: native · <class> (owner <owner>) · unarmed: no build of the chain registry` and runs no
resolver, the same way the `purpose` arm prints such an owner unarmed, so its members are not counted.

**Pinned forms.** A pin is written `@` and eight hex digits. A pinned tag (`kit.y@1a2b3c4d`) is
legal only on `amends` and `supersedes`, and resolves when some committed revision of the tag's unit
text hashes to it. A pinned clause id (`cl-dTrueNorth-0001@1a2b3c4d`) is legal only on
`carries-clause`, `caused-by` and `implements`, and resolves when the clause's text at the design baseline or in some committed
revision of the design view hashes to it, so a pin written before a deviation moved the clause still
resolves.

**Where edges are read.** Beyond the `**Edges:**` line: a record's `**Serves:**` line as `serves` and
its `**Caused-by:**` and `**Made-by:**` lines, or a typed record's `- **Caused-by:**` and
`- **Made-by:**` fields, each key once, read by memory-tree's one header reader; a spec's `**Carries:**` line as `carries-clause`; a
work order's `gov:handoff` marker's `unit=` and `build=` as `serves`; an instruction unit's `edges`,
`scope`, `required-by` and `enforced-by`; a code note's `refs=` segment; a code note's span as
`part-of` its tags, the edge carrying the span's first and last line, and a `gov:feature` anchor as
`implements` sourced at the definition it heads, both from `annotations.py spans`; a bug class's
`from:` as one `found-by` edge to the review records its items name, never the finding id, from
`gotchas.py --front-matter`; a map dossier's claimed keys and the tracked paths its globs attribute as
`part-of` its feature, from the codebase-map kit's `gen_map.py --dossiers`, its `decisions` list read as
no edge since `decided-by` is derived; a decision log row as `decides` its `decides=` targets and the
commit that first wrote it, from `row_grammar.py --decisions --json`; and a commit's trailers,
`Pass:`, `Gov-Unit:` and `Gov-Item:` as `serves`, `Gov-Act:` as `made-by`, `Gov-Session:` as
`runs-in` and `Decided:` as `decides`. The trailer keys are the `[[trailer]]` rows of `edges.toml`. A
row may carry no `type`: it registers a key that carries a value and no edge, which `Gov-Transition:`,
`Gov-Policy:`, `Red-fix:`, `Commit-Checked:`, `Gov-Mint:` and `Gov-Squash:` are, so gov's one trailer reader reads it and no edge
is read from it. `Gov-Squash: union` says that a squash carries the trailers of the commits it squashed: see
[Squashed commits](deploy.md#squashed-commits). `Gov-Mint: <full sha>` is the lander's mark on its kit-version mint, the sha of the tip
it minted onto: the routed-commits leg admits a mint that names no unit where its subject is
`mint: kit versions onto <remote>/<branch> at <sha8>`, its `Pass:` reads `none` alone, and the sha opens
with that `<sha8>`, and counts it as a lander mint. `Commit-Checked: unattended@<kit version>` is written by the unattended commit check
onto a pass commit it admitted, and a pass commit without it is one the check never saw, which the
`hooks.bypass` policy key records and, set to `refused`, refuses. It is written with `--where start`, at
the start of the trailer block, so the charter's agent-commit trailer stays the message's last line.
That same check asks the trailer reader's `attribution` verb of every message a bound run's commit
carries, `Pass: none` included: the value is read from the charter's `Commit trailer` fact line in
`AGENTS.md`, and a `Co-Authored-By:` line naming the charter's address with another value, or any
line after the charter's trailer, is refused with code 49 naming the line to end the message with.
The check reads such a line anywhere in the message as git will keep it,
whether or not git reads it as a trailer, so prose after it does not hide it. The charter's trailer
followed by trailing whitespace reads as git's cleanup will commit it, without that whitespace. A
message with no such line is admitted. A charter with no fact line is admitted too, and the check
prints `unattended: --check-commit did not check attribution:` with the reason, since no attribution
was checked.
Where no `edges.toml` is installed, or it holds no `[[trailer]]` row, the reader reads a closed floor of
keys, `Pass`, `Decided`, `Gov-Transition`, `Gov-Policy`, `Red-fix`, `Commit-Checked` and `Gov-Act`, refuses any other by name, and
says once on stderr that the check was skipped; a table with rows decides alone. A `serves` trailer is read as edges only when every comma-separated target is a well-formed address; a
value of prose, or `none`, is counted unread and is neither an edge nor a red, and `--check` prints the
count. A spec's `### Edges` block declares `consumes-from` and `hands-off` between unit ids, whose
inverses are `consumed-by` and `receives-from`; the memory hygiene check parses that block.

These lines are red: a malformed edge line, every one named in a single refusal; a type the set does
not hold; a declared inverse or a declared `cites`; a target outside its type's `To`; a pin on any
type but the two above, or one written behind `:`, `/` or `=`, or with a hash that is not eight hex
digits; a pin that matches no revision; a `promoted-from` edge anywhere but `instructions.edit`'s
change record; and a target that resolves to nothing. A `serves` id no spec defines is counted, not
red, since the hygiene check already reds it. Nothing grades an edge's source against `From`, and an
id's section (`PLAY-dOrderedCharter-24#goal`) stays `unarmed`.

- **List the set:** `python tools/playbook/edge_grammar.py --list` prints each type with its inverse,
  `From`, `To` and `Pin`, then `edges: 28 types, 27 declared, 1 derived` and the trailer keys.
- **Check a file:** `python tools/playbook/edge_grammar.py --parse memory/guides/BUILD-METHOD.md`
  prints each edge and each red, then the derived inverses or the red count. It exits 1 on a red.
  `--parse` refuses, exit 2, a file whose path sits outside the repository, as one spelled through a link does,
  because no line of the index names it.
- **Check the tree:** `python tools/playbook/edge_grammar.py --check` reads every site and the commit
  trailers since the compare base (`--base <rev>` names another), resolves every target, and prints one
  line per red, then the edges by type and by site. The `edges` leg of the `tags` pack runs it.
- **Count each edge per source and per target:**
  `python tools/playbook/edge_grammar.py --cardinality --registry` counts every edge the tree check
  reads, plus the build README relations, against the
  `cardinality` each declared row of `edges.toml` carries: one `supersedes` per target, since a node has
  one successor, and one `caused-by` per source, since a record has one cause; every other type is `many`.
  `--registry` also checks that each record kind whose fields name a bounded type carries the same
  bounds in its `cardinality` cell. It prints one line per violation and exits 1, or the edges and types
  it read and exits 0. Two records superseding one decision on two branches merge clean in git, and this
  reds the merged tree; `--fixture --plant cardinality-merge` shows it. The `edge cardinality` leg of the
  `tags` pack runs it.
- **See it red:** `python tools/playbook/edge_grammar.py --fixture --plant outside-to` checks a planted
  `layer=kit.x` and exits 1. <!-- usage: script:tools/playbook/edge_grammar.py bbbb4ab6 -->

## The three keys

Each is set in `.governance/policy.toml` and read at the landed revision with `policy.py get`.

| Key | Values | Default | What it does |
|---|---|---|---|
| `tags.slice` | `leaf`, `subtree` | `leaf` | `show` returns the tag's row alone, or every tag with it as a dot-prefix too. <!-- usage: policy:tags.slice ab6b3cdb --> |
| `tags.retired-cites` | `refuse-new`, `warn`, `allow` | `refuse-new` | New text citing a retired tag: red, a `WARN` line, or silent. Text already at the base is never red. <!-- usage: policy:tags.retired-cites 48b48173 --> |
| `tags.bare-refs` | `charter-only`, `unique`, `never` | `charter-only` | A bare name resolves to the `practice` namespace alone; against every namespace, red where two match; or is red anywhere outside the charter. <!-- usage: policy:tags.bare-refs e06fd8cb --> |

```toml
[tags]
slice = "subtree"
```

## What it does not check

It reads no code, grades no citation under `memory/builds/`, and grades no citation into an
`unarmed` namespace; each is counted in the summary. A tag-shaped word in prose that is not in a
backticked or bracketed span is not read at all. A pending `purpose-source` whose file never lands
stays pending, printed by name on every run and never red, and a path-only source grades no member.
