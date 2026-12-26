# The adopt program, `core.py adopt`

**What it is.** The program the core's own command runs in a repository that already has practices of its
own: it takes a census of them, asks the owner to rule on each, finds the decisions its documents hold and
has two raters class them, where the codebase map is installed reconstructs dossiers for the code no
dossier claims, and keeps its own harness instruction files as legacy blocks of the charter, for the owner
to rule paragraph by paragraph. Every record it writes goes through the record door under the build and unit the owner opened
for the adoption, so it runs only with `--build <slug>` and `--unit <id>`, and refuses without them. It is
not `govkit adopt`, which writes the install receipt.

## The verbs, in order

```text
python <prefix>/playbook/core.py adopt census      --build <slug> --unit <id>
python <prefix>/playbook/core.py adopt practices   --build <slug> --unit <id> [--rule <census record> <ruling> --reason <text>]
python <prefix>/playbook/core.py adopt decisions   --build <slug> --unit <id> --candidates
python <prefix>/playbook/core.py adopt decisions   --build <slug> --unit <id> --rate <labels-a> <labels-b>
python <prefix>/playbook/core.py adopt decisions   --build <slug> --unit <id> --ratify [<candidate id> ratified|declined --reason <text>]
python <prefix>/playbook/core.py adopt reconstruct --build <slug> --unit <id> [--land <dossier> --reconstructed-from <sha> --source <path>...]
python <prefix>/playbook/core.py adopt instructions --build <slug> --unit <id> [--rule <key> import|translate <tag>|retire --reason <text>]
```

`core.py` runs each verb through `adopt_program.py` in the memory-tree kit, and `adopt instructions`
through `adopt_instructions.py` beside it in the playbook kit. A ruling, `--rule` or `--ratify <candidate id>`, is the owner's: `core.py`
dispatches it only from an interactive terminal, the owner proof, and the program refuses it from a
session holding the build lease.

### 1. `adopt census`

Reads the tree at HEAD and never runs anything in it. Each practice becomes one `census` record, caused by
the unit, ranked by how many instances it has, largest first. A second run at the same commit writes nothing:
the door answers `exists` for each record. The census prints `heat — not installed` until the heat
ranking lands.

| Class | Found by |
|---|---|
| `lint-config` | a tracked `.eslintrc*`, `.prettierrc*`, `.editorconfig`, `.flake8`, `.pylintrc`, `.shellcheckrc`, `.golangci.yml`, or a `[tool.<linter>]` table of `pyproject.toml`, one practice per tool |
| `ci-job` | each job of `.github/workflows/*.yml`, `.github/workflows/*.yaml`, `.gitlab-ci.yml` and `azure-pipelines.yml`, its own practice; `refused: <pattern>` when a line of the job names a publish, push, deploy or apply verb of `CI_REFUSE_PATTERNS` in `adopt_program.py`, read after git's `-C <dir>`, `-c <key>=<value>` and `--<name>=<value>` options and a leading `npx`, `pnpm dlx` or `yarn dlx` are folded away; else, in a GitHub workflow, `refused: write-all` or `refused: <scope>: write` when the job or its workflow grants write under `permissions:`, else `refused: secrets.<name>` when the job reads a secret other than `secrets.GITHUB_TOKEN`, spelled `secrets.<name>`, `secrets['<name>']` or `secrets["<name>"]`, else `refused: secrets inherit` when the job is keyed `secrets: inherit`, else `refused: no permissions block — default token grant unknown` when neither the job nor its workflow carries a `permissions:` key, since the token's grant is then the repository's default, which the census cannot read; in a GitLab or Azure job, else `refused: opaque step <key> <value>` when a line is keyed `trigger:`, `include:`, `extends:` or `<<:` in GitLab, `task:` or `template:` in Azure, since it runs text the census does not hold, or, in GitLab, `refused: opaque step !reference <value>` or `refused: opaque step alias *<name>` when a line's value is a `!reference` tag or an alias, since the job's text arrives from elsewhere, and every job of a GitLab file with a top-level `include:` reads `refused: opaque step include <value>`, since an included file may define or override any job; an Azure stage template or job template, a `- template:` item under `stages:` or `jobs:`, is a census row of its own reading `refused: opaque step template <value>`, and every row of an Azure file holding a top-level `extends:` template reads `refused: opaque step extends <value>`, since the census never reads a template's text; else `refused: unreadable credentials <name>` when the job references a variable, as `$name`, `${name}`, `$(name)`, `$env:name` or `%name%`, whose name holds `token`, `secret`, `password`, `passwd`, `key`, `credential` or `auth`, since neither dialect carries a grant the census can read; in a GitLab job, else `refused: unreadable credentials <key>` when a line of the job is keyed `secrets:` or `id_tokens:`, `<key>` that key's name, since those keys deliver a credential through no variable the census reads. Credentials in a top-level, pipeline-level or stage-level `variables:` block, in GitLab's `default:`, or in a workflow-level `env:` refuse every job that block applies to. A GitLab job is read with the lines of `default:`'s `before_script`, `script` and `after_script`, which run in every job. A `!reference`, alias or merge key under `default:` refuses every job in the file. Each job then reads `refused: opaque step <key> default:<child>`, `<child>` the child of `default:` holding it, since its text arrives in every job from elsewhere |
| `decision-doc` | each directory named `adr` or `decisions`, and each tracked `DECISIONS.md` outside the memory root |
| `codeowners` | `CODEOWNERS`, `.github/CODEOWNERS` or `docs/CODEOWNERS` |
| `comment-convention` | `TODO(`, `FIXME` and `XXX` markers, one practice per marker, counted by `git grep -c` |
| `instruction-file` | `CLAUDE.md`, `GEMINI.md`, `.github/copilot-instructions.md`, `.cursorrules` |

A GitLab `$[[ ... ]]` interpolation refuses the job whose lines hold it, and every job in the file when it sits outside a job, because its value comes from the pipeline's `spec:` header or from its caller.

A job whose inline scalar continues on a deeper line, an item `- npm` with `publish` under it, reads `refused: unreadable multi-line scalar <key>`, `<key>` the key the scalar sits under, since the census cannot tell which command it runs; a comment-only line below an item is skipped as a blank one is, so it refuses nothing.

A top-level `before_script:` or `after_script:` joins every GitLab job's lines, as `default:`'s do, and a `!reference`, alias or merge key in a top-level `variables:`, `workflow:`, `image:`, `services:`, `cache:`, `before_script:` or `after_script:` refuses every job in the file as `refused: opaque step <key> <block>:<child>`, `<block>` that top-level key and `<child>` the key holding it.

A CI file holding U+0085, U+2028 or U+2029 refuses every job in the file as `refused: unreadable line break U+<hex>`, because YAML 1.1 reads each as a line break and YAML 1.2 does not, so the census cannot know the file's lines. Such a file also prints a row of its own, `<path>#(file)`, with the same state, so a break that hides a job's head, or every head, still leaves the file in the census.

An Azure `variables:` block, at the pipeline, a stage or a job, is read as a closed set of item forms: a list item `- name:`, `- group:` or `- template:`, or a plain mapping key. Any other item, a mapping key opening `${{`, a scalar value on the key's line, or a flow-style value or item refuses every job the block applies to as `refused: unreadable variables item <form>`, `<form>` being `expression` for a `${{` key or a scalar, `flow` for a flow-style value or item, and the item's first key otherwise. A value on the key's line, or an item line, that is exactly `[]` or `{}` once its comment is cut declares no variable and refuses nothing, and `[ ]` with a space reads `flow`. A `- group:` item reads `refused: unreadable credentials group <name>`, and a pipeline-level or stage-level `- template:` item `refused: unreadable credentials template <path>`, since their values live outside the file; a job-level `- template:` item keeps the job's `refused: opaque step template <path>`.

The memory root and gov's own installed kits are outside every class. A record's `Paths` names at most five
paths, then `+<n>`.

### 2. `adopt practices`

With no flag it lists each practice no `ruling` names, in rank order, with its recommendation and how it
reads until the owner rules. `--rule <census record> <ruling> --reason <text>` writes one `ruling` record,
the ruling one of `import`, `translate`, `alongside` or `retire`. A practice takes one ruling, and a
`refused` CI job is never imported.

`retrofit.practice-pending` says what an unruled practice reads: <!-- usage: policy:retrofit.practice-pending e4142a33 -->

| Value | Recommended ruling | An unruled practice reads |
|---|---|---|
| `alongside` (the default) | `alongside` | alongside, kept as it is |
| `propose-retire` | `retire` | `retire proposed`, kept as it is until the owner rules |

No value ends a practice the owner has not ruled on.

### 3. `adopt decisions`

`--candidates` prints one `<candidate id>` TAB `<text>` line per candidate: each `##` section of a decision
document, or its title where it has none, and, under `docs-and-trailers` only, each `Decided:` commit
trailer. A candidate's id is the first 8 hex digits of the SHA-1 of its source and anchor, and a candidate the
owner declined is never listed again. Two raters label every candidate in the rubric's classes, one labels
file each, and `--rate <labels-a> <labels-b>` computes their agreement, Cohen's kappa:

- below the floor nothing moves: one `re-dispatch` is drawn on the build's rework budget, the verb exits 3
  naming the agreement, the rubric is revised and the candidates rated again; once the rounds pass
  `flow.route-backs`, or the budget is spent, it exits 3 naming that bound;
- at or above it the verb writes the routing record, `<date>-build-<unit id>-decision-routing.md`, one row
  per candidate with both labels, its settled class and its origin. Both raters' class settles it; where they
  differ it is settled `split`, and a split candidate is never major.

`retrofit.decisions` says who settles them: <!-- usage: policy:retrofit.decisions 57cefd0a -->

| Value | Candidates | Waits on the owner |
|---|---|---|
| `author-rubric` (the default) | the decision documents | nothing: `--ratify` lists none |
| `docs-owner-ratifies` | the decision documents | each candidate settled `major` and each `split` one |
| `docs-and-trailers` | the documents and the `Decided:` trailers | each candidate settled `major` and each `split` one |

`--ratify` lists the candidates waiting, and `--ratify <candidate id> ratified|declined --reason <text>`
writes the owner's `ruling`. A declined decision reads `rejected`; the routing record itself is never
rewritten.

### 4. `adopt reconstruct`

`retrofit.reconstruct` says when the code no dossier claims is reconstructed: <!-- usage: policy:retrofit.reconstruct 9499c34d -->

| Value | What `adopt reconstruct` does |
|---|---|
| `on-touch` (the default) | prints `reconstruct — not run` and writes nothing; a unit pass reconstructs on first touch |
| `at-adoption` | runs once, after a census: a second run refuses naming the first brief |
| `on-ask` | runs each time the owner asks |

A run writes a `research` record, `<date>-build-<unit id>-reconstruct-brief.md`, caused by the newest census
record, naming each code path no dossier names, per top-level directory, for an agent to write the dossiers.
With the codebase map absent it prints `reconstruct — nothing: the codebase map is not installed`.
`--land <dossier> --reconstructed-from <sha> --source <path>...` lands one returned dossier under the map's
`features/` with its origin line under its title, and refuses a name already there.

### 5. `adopt instructions`

What install does with a harness file of your own. The renderer's `entry-files` scope wires `CLAUDE.md`,
`GEMINI.md`, `.github/copilot-instructions.md`, `.cursorrules` and `.windsurfrules` to `AGENTS.md`, and
refuses a file that is already there and is not wiring, naming this verb; `--force` would replace it and lose
its text. `adopt instructions` keeps the text instead:

- **The block.** Each such file, a regular file holding at least one paragraph, is appended to the charter
  after the `gov:playbook` region as one legacy pair, its bytes verbatim between
  `<!-- gov:legacy src=<path> -->` and `<!-- /gov:legacy src=<path> -->`, a final newline added where the
  file lacks one. Every pair is read back byte-equal before the file is removed. The render keeps the
  charter's tail as written, so the block survives every render. Then the `entry-files` scope runs with no
  `--force` and writes each captured file's wiring fresh. A file that is already wiring, an `@AGENTS.md`
  import line or a copy of the charter, is never captured, and a second run appends nothing.
- **The list.** Each pair is one row of `instructions-legacy.txt` under the memory root's `project/` folder,
  keyed `AGENTS.md#legacy:<path>` and counting the pair's paragraphs. The list is shrink-only from install
  on: the `ratchet (never gains)` leg reds a row added after it. The charter's check, which the
  `kit wiring (every descriptor's check)` leg runs in your tree, reds a pair with no row, a row with no pair, a count the pair does not
  hold, and a pair whose markers do not parse, naming its line.
- **Ruling a paragraph.** With no flag the verb lists each paragraph still in a pair: its key
  `<path>#p<sha8>`, the first eight hex digits of the SHA-256 of its text with whitespace folded, so a
  re-wrapped paragraph keeps its key, its first 80 characters, and three rulings: `import`,
  `translate <tag>` naming the gov unit sharing most words with it, and `retire`. A paragraph is a run of
  lines between blank lines, a fenced block kept whole. `--rule <key> import|translate <tag>|retire --reason <text>`
  writes one `ruling` record whose origin is `imported:<path>`, then applies it: `import` adds the overlay
  unit `repo.legacy.<file stem>.<n>` holding the paragraph's text through the instruction command, and
  `translate` the same unit amending the gov unit `<tag>`; `retire` adds nothing. The paragraph leaves its
  pair and the row's count falls by one; at none the pair and the row go. A key takes one ruling, and a
  second is refused naming the first.
- **The strict case.** Under `instructions.legacy = "refuse"`, the strict preset's value, the charter's check
  reds every pair, so an install that carried a harness file of its own cannot land until every paragraph is
  ruled. The verb prints `legacy — refuse: <n> paragraph(s) to rule before the first landing`.

## What `origin` means on a record

Every record the record door writes carries an origin, derived by the door and never typed: a typed kind's
`- **Origin:**` field after its `- **Made-by:**`, an untyped kind's `**Origin:**` line after its header
lines.

| Origin | Means |
|---|---|
| `written` | written as it happened, the default |
| `reconstructed@<sha8> <sources>` | rebuilt later from those sources at that commit; the door checks the commit and that each source is a file at it (`--reconstructed-from <sha> --source <path>...`) |
| `imported:<path>` | carried in from a tracked file outside the memory root (`--imported-from <path>`) |

A record written before origins existed carries no `**Origin:**` line and reads as unrecorded. The door
refuses `--field Origin=<value>`, as it refuses `--field Made-by=<value>`.
