# TOOL-dFreeFlow-15 — positional grades a handed record's text where the record lives, not in the copy a rendered handoff carries

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 71ac11eeb · streams tooling · order 7

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md) | log | TOOL-dFreeFlow-1 TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 |
| [2026-12-14-build-TOOL-dFreeFlow-15-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dFreeFlow-15-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dFreeFlow-15-deviation-14.md](../build/2026-12-14-build-TOOL-dFreeFlow-15-deviation-14.md) | deviation | — |
| [2026-12-14-build-TOOL-dFreeFlow-15-red-fix-4.md](../build/2026-12-14-build-TOOL-dFreeFlow-15-red-fix-4.md) | red-fix | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-4-builder.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-4-builder.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-5-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-5-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-6-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-6-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-brief.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-15-fold.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-15-fold.md) | research | — |
| [2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md](../reviews/2026-12-20-review-TOOL-dFreeFlow-13-closing-diff-review-round2.md) | diff-review | TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 |
| [2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md](../../dGradedGrowth/build/2026-12-20-build-TOOL-dGradedGrowth-5-seen-red.md) | log | TOOL-dGradedGrowth-5 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 |

<!-- /gen:spec-records -->

## 1. Goal

The `positional` arm stops reading a line inside a handed record block of a rendered handoff as a
file:line or section citation. A handoff is frozen, because its marker pins its task's sha and the
next handoff's `Framed by:` line pins that sha again, so a citation it copied can never be fixed
there. The record it was copied from stays graded, so the citation is red exactly once, where an edit
can clear it.

## 2. Scope (IN)

- **S1** — `derive_handed_lines(text)` in `tools/playbook/positional.py`: the lines of `text` inside
  the fence of every block a `record:` fact line heads, each mapped to its record's path, walking
  into the content of a handed block of any other key form, as §4 "The handed lines" states.
  Observed by AC1 and AC5.
- **S2** — `read_handed_lines(root, paths, memory_root)` in `tools/playbook/positional.py`: for each
  of `paths` that is a Markdown file directly under a build's `prompts/` folder and holds an unfenced
  `gov:handoff` marker line, `derive_handed_lines` of its text, as §4 "The reader" states. Observed
  by AC1, AC3, AC5 and AC6.
- **S3** — `load_roles_lib()` in `tools/playbook/tag_index.py`, the factory of the playbook kit's
  reach to the roles kit's `roles_lib`, beside `tools/playbook/tag_index.py#load_memory_tree`.
  `tools/playbook/edge_grammar.py#read_handoff_edges`, the first instance, calls it in place of its
  own reach. Observed by AC6 and AC7.
- **S4** — The two population readers skip every hit on a handed line:
  `tools/playbook/positional.py#read_file_line_rows` and `tools/playbook/gov_tag.py#read_positional`,
  each with a `handed` list the caller may pass to collect what was skipped, as §4 "The two readers"
  states. `tools/playbook/positional.py#read_section_rows` and
  `tools/playbook/positional.py#read_held_rows` pass it through. Observed by AC1, AC3 and AC5.
- **S5** — `tools/playbook/positional.py#check_positional` prints one `positional — handed:` line per
  skipped hit and counts them in its summary line, as §4 "What the check prints" states. Observed by
  AC5.
- **S6** — `positional.py shrink`, run in the unit's commit, writes `memory/project/positional-refs.txt`
  without the twelve rows S4 leaves stale, as §4 "The list's stale rows" states. Observed by AC4.
- **S7** — The plant `positional-handed`: its name in `PLANTS` and its branch in
  `tools/playbook/gov_tag.py#run_positional_plant`, and its rows in
  `tools/playbook/positional.py#SELFTEST_ROWS`, as §4 "The plant" states. Observed by AC5.
- **S8** — The docs: the module docstring of `tools/playbook/positional.py`, the positional paragraph
  of `tools/playbook/README.md`, and the **positional** bullet of `help/tags.md`, each stating the skip
  and what it does not check (§4 "What this does not check"). Observed by AC8.

## 3. Non-goals (OUT)

- No edit of any rendered handoff, the four of brief item 1 included, and no edit of any brief.
- No change to `tools/playbook/positional.py#read_grandfathered`, `#check_pins`, `#check_symbols`,
  `#run_pin` or the producers limb. Their reasons are in §4 "What this does not check".
- No skip of a block whose fact key is `blob:` or `cmd:`. Only a `record:` key names a record the
  tree holds, so only its copy has a source the arm grades.
- No change to the roles kit, its grammar, its renderer or its spawn guard.
- No change to `tags.positional`, its modes, or the producer list.
- No kit version constant moves: the lander mints each kit's bump.
- The `deviation.approval` and `deviation.gate` policy keys, dDeclaredLoop, and every other deferred
  chain build's roster or design.
- Any dClosedLoop design record, its spec, or its clause ids.
- The deviation record's grammar, fields and closed sets, which dTrueNorth owns.
- Removing the hand-back route: it stays reachable under `build.divergence: hand-back`.
- The spec audit, the closing review protocol and the prompt-writer cycle.
- Gate ceilings, held self-tests, Claude Code itself, and other repositories.

### Edges

none

## 4. Design

### What reds today

Each of the four handoffs carries one section citation, the build method's M4 written positionally,
on one line: line 195 of the two prompt-writer handoffs and line 131 of the two spec-writer handoffs
(`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer.md@7a603be6:195`,
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-2-spec-writer.md@8080171d:131`,
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-1-prompt-writer.md@731e6906:195`,
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-14-2-spec-writer.md@4de8eaf9:131`).
Each line is the copy of the promotion brief's prompt line. Commit `7a24a8ef0` rewrote that line in both
briefs to cite the section by its alias tag, and could not rewrite the copies. The four handoffs landed
in `b3bcd74c4`, an ancestor of `7df155b76`, and `git diff --stat 7df155b76 dfd4027dd -- tools/
memory/project/` prints nothing, so the tree at `7df155b76` reds them as HEAD does.

The section population is `tools/playbook/gov_tag.py#read_positional`: one `git grep` over tracked
Markdown for the `POSITIONAL_RE` shape, reading fenced lines and unfenced lines alike. The file:line
population is `tools/playbook/positional.py#read_file_line_rows`, through
`tools/playbook/positional.py#read_git_grep`, also fence-blind. The symbol reader already reads only
unfenced lines, through `ti.scan_unfenced` (`tools/playbook/positional.py#read_symbol_citations`). The
handoffs sit under `memory/builds/`, a frozen prefix (`tools/playbook/positional.py#derive_frozen`),
but a frozen record is exempt only for pins, symbols and grandfathered file:line rows, and these lines
were written after the check landed.

### The handoff, as a file holds it

The brief's goal names a file "whose first line is a `gov:handoff` marker". That holds for the prompt
an agent is sent, which `tools/roles/roles_lib.py#extract_prompt_marker` reads. It does not hold for
the committed record: each of the four opens with its `**Serves:**` line and carries its marker on
line 6 (`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-2-spec-writer.md@8080171d:1`,
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-2-spec-writer.md@8080171d:6`).
Read literally, the goal skips none of them and brief item 1 fails. So a handoff is read here as every
file reader of the roles kit reads its own marker: `tools/roles/roles_lib.py#extract_unfenced_marker`,
the first unfenced line `MARKER_RE` matches whole. That is the one reader its docstring names for a
file's own marker.

The folder is the brief's: a path matching `<memory_root>/builds/<slug>/prompts/<name>.md`, one
segment each, the folder `tools/roles/roles_lib.py#WORK_ORDER_KIND` names for the work-order kind. No
tracked file sits deeper under a `prompts/` folder (`git ls-files 'memory/builds/*/prompts/*/**'`
prints nothing, DERIVED at writing).

### The handed lines

A handed block, as `tools/roles/handoff.py` writes it, is a heading, a blank line, an unfenced fact
line `FACT_RE` matches, a blank line, and its content inside a fence of backticks one longer than the
longest run it holds (`tools/roles/roles_lib.py#render_handed_fence`). The spawn guard refuses a
handed block whose next non-blank line after the fact line is not a fence opener
(`tools/roles/spawn-guard.js@4178dd37:278`).

`derive_handed_lines(text)` returns a dict, line number to record path. `lib` is `ti.load_roles_lib()`.

1. `text` is split at `"\n"`, each line's trailing `"\r"` dropped. `read` is the set of line numbers
   `lib.read_unfenced_lines(text)` yields with a line.
2. For each line `n` of `read` that `lib.FACT_RE` matches whole, `k` is the first line after `n` that
   is not blank. Where there is none, or `k` is in `read`, the block hands no fence and adds nothing.
3. Otherwise the fence runs from `k` to `j`, the line before the next line of `read` after `k`, or the
   last line where the walk ends inside it. The renderer writes a blank line after every block, so `j`
   is the fence's closing line.
4. Where the key opens `record:`, each line `k` through `j` maps to the key's path: the text after
   `record:`, up to its last `@`.
5. Where the key has another form, its content, lines `k + 1` through `j - 1`, is walked by
   `derive_handed_lines` in turn, and each line `m` it returns maps as line `k + m`.

Step 5 is what clears the two prompt-writer handoffs. Their copy sits in a `record:` block nested in
the `cmd:` block that hands the spec-writer's work order, inside a four-backtick fence
(`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer.md@7a603be6:79-81`,
`memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-1-prompt-writer.md@7a603be6:191`).
A scratch reader without step 5 cleared the two spec-writer handoffs and neither prompt-writer
handoff, measured at writing over `dfd4027dd`.

### The reader

`read_handed_lines(root, paths, memory_root)` returns `{path: derive_handed_lines(text)}` for each of
`paths`, sorted and distinct, that passes three tests in order, and holds no other path:

1. The path matches the folder shape of "The handoff, as a file holds it".
2. Its text, read as UTF-8 with replacement and CRLF folded, contains `<!-- gov:handoff `. A path
   failing this loads nothing, so a tree with no handoff never reaches the roles kit.
3. `lib.extract_unfenced_marker(text)` is not None.

A path whose dict is empty is left out. A file that cannot be read is left out, as
`tools/playbook/positional.py#read_symbol_citations` leaves one out.

### The roles reach

`tools/playbook/edge_grammar.py#read_handoff_edges` reaches `roles_lib` through `resolve_kit_dir`, a
`sys.path` append and an import. This unit's reader is the second instance of that reach, so it is
extracted. `load_roles_lib()` sits in `tools/playbook/tag_index.py` beside
`tools/playbook/tag_index.py#load_memory_tree`, takes the same shape and is cached the same way. It
resolves the `roles` kit's `roles_lib.py` through `policy_value.resolve_kit_dir` from `KIT_DIR`,
appends the directory to `sys.path` where absent, and returns the imported module. A `LookupError`
raises `TagError("the positional arm reads a rendered handoff's handed blocks through the roles kit's
roles_lib.py: <its text>")`.

`read_handoff_edges` then reads `lib.MARKER_RE` and `lib.read_unfenced_lines` from
`ti.load_roles_lib()`. Its edges are unchanged. A missing roles kit now raises `ti.TagError`, which
`edge_grammar.py`'s `main` already catches as a refusal, where before a bare `LookupError` escaped.

### The two readers

- `read_file_line_rows(root, memory_root, handed=None)` reads its grep with `numbered=True`, calls
  `read_handed_lines` once over the hit paths, and drops each match on a line the result maps. Where
  `handed` is a list, it appends `(path, line, reference, record path)` for each dropped match.
- `read_positional(root, handed=None)` keeps each hit's line number. Where any hit path holds a
  `/prompts/` segment, it calls `positional.read_handed_lines(root, <the hit paths>,
  positional.read_memory_root(root))` once, and drops and collects alike. It imports `positional` inside the function, as `gov_tag.py` already does
  at its other two imports of it.
- `read_section_rows(root, handed=None)` passes `handed` to `read_positional`.
  `read_held_rows(root, kit_rel, memory_root, listed, handed=None)` passes it to both readers.

Every verb reads the same measurement: `check`, `list`, `seed`, `shrink` and
`gov_tag.py --list-positional`. A caller passing no list still drops, so no reader sees a population
the check does not. The out-parameter is the idiom `ti.scan_unfenced`'s `unclosed` list already uses.

### What the check prints

`check_positional` passes a list to `read_held_rows`. For each entry, sorted, it adds the line
`positional — handed: <path>:<line> <reference> (copied from <record path>)` to its printed lines,
after the grandfathered lines. The count is `counts["handed"]`, and the summary line reads
`… <g> grandfathered, <h> handed copies, <s> stale; …`. A handed copy is printed and never red, under
every mode. Over HEAD the arm would print 16 such lines in 10 handoffs (PINNED, measured by a scratch
reader of this design at `dfd4027dd`).

### The list's stale rows

Twelve listed rows hold a reference that, after S4, no unhanded line carries: rows of six aKeptRoute
handoffs, `2026-12-02-prompt-KICK-aKeptRoute-1-3-prompt-writer` through `-1-8-spec-writer`, widened
when those handoffs copied their revision briefs (PINNED, measured at `dfd4027dd`). Under
`shrink-only` a stale row is red, so the unit's commit runs `python tools/playbook/positional.py
shrink` and carries the list it writes. The revision briefs' own rows stay listed, since their
citations are not copies. A `shrink` that drops a row naming any other file departs from this spec,
and AC4 reds it: the arm then read a population this measurement did not.

### The plant

`positional-handed` commits, in the fixture tree, `POS_CODE` as `POS_MOD` and three records under
`memory/builds/x/prompts/`. No `positional.py` lands in the fixture, so no record is grandfathered.
`<cite n>` is `derive_cite(n)` and `<M9>` is the build method's M9 written positionally, both composed
in `gov_tag.py` so no Markdown file of the tree carries them.

- The brief `B`, `2026-01-01-prompt-PLAY-x-1-brief.md`: the one line `see <cite 1>, per <M9>`.
- The fold `F`, `2026-01-01-prompt-PLAY-x-1-fold.md`, which carries no marker: lines 7 to 13 of `H`
  below, with `see <cite 1> again` as its content line.
- The handoff `H`, `2026-01-01-prompt-PLAY-x-1-2-spec-writer.md`, line by line:

| Line | Text |
|---|---|
| 1 | `**Serves:** log PLAY-x-1` |
| 3 | a `MARKER_RE` line: role `gov-spec-writer`, build `x`, unit `PLAY-x-1`, item `-`, `path=` `H`'s path, both shas twelve zeros |
| 5 | `## Task` |
| 7 | `### brief:goal` |
| 9 | a fact line, key `record:<B's path>@000000000000`, class `claimed` |
| 11, 13 | a three-backtick fence |
| 12 | `see <cite 1>, per <M9>` |
| 15 | `### input:work-order` |
| 17 | a fact line, key `cmd:000000000000:000000000000`, class `witnessed` |
| 19, 29 | a four-backtick fence |
| 20 | `### brief:items` |
| 22 | a fact line, key `record:<B's path>@000000000000`, class `claimed` |
| 24, 26 | a three-backtick fence |
| 25 | `see <cite 1>` |
| 28 | `and <cite 2>, the work order's own line` |
| 31 | `and <cite 3>, outside every handed block` |

Every other line up to 31 is blank. The plant runs `check`, then says
`the handoff's rows: <refs>`, the references of the tree's rows whose path is `H`, sorted and
comma-joined, read through `pos.read_file_line_rows` and `pos.read_section_rows`. It returns the
check's exit.

The check reds `B` for `<cite 1>` and `<M9>`, `H` for `<cite 2>` and `<cite 3>`, and `F` for
`<cite 1>`. It prints three handed lines, each copied from `B`: `H`'s line 12 for `<cite 1>` and for
`<M9>`, and `H`'s line 25 for `<cite 1>`. Its summary counts `3 handed copies`. The plant says
`the handoff's rows: <cite 2>, <cite 3>`.

`SELFTEST_ROWS` gains the ten rows below, each reading exit 1. In a row, `{code}` stands for
`POS_CODE` as the existing rows write it, `<B>`, `<H>` and `<F>` stand for the three paths under
`memory/builds/x/prompts/`, and `<M9>` is spelled out, since `read_positional` reads no `.py` file.

| Row | The line it must print |
|---|---|
| 1 | `tags: positional · unlisted · <B> · {code}:1` |
| 2 | `tags: positional · unlisted · <B> · <M9>` |
| 3 | `tags: positional · unlisted · <H> · {code}:2` |
| 4 | `tags: positional · unlisted · <H> · {code}:3` |
| 5 | `tags: positional · unlisted · <F> · {code}:1` |
| 6 | `positional — handed: <H>:12 <M9> (copied from <B>)` |
| 7 | `positional — handed: <H>:12 {code}:1 (copied from <B>)` |
| 8 | `positional — handed: <H>:25 {code}:1 (copied from <B>)` |
| 9 | `3 handed copies` |
| 10 | `the handoff's rows: {code}:2, {code}:3` |

### What this does not check

- A `record:` key whose path the tree does not hold. The card, keyed `record:card/<session id>`
  (`tools/roles/roles_lib.py#derive_fact_class`), is the measured case: 215 card blocks in handoffs at
  `dfd4027dd`, PINNED. Its copy is skipped and its source is graded nowhere, as the card itself is not.
  A record renamed or deleted after the handoff is the same.
- That the copy equals its source. The block's key pins a blob, and the spawn guard compares it at
  the spawn. This arm reads lines, not blobs.
- A copy outside a handed block, such as a brief's line a prompt-writer retyped into its framing. It
  is graded as authored text.
- A `blob:` or `cmd:` block's own lines. They are graded, since no tracked record is their source.
- A fence that opens on the line right after a handed block's closer. It is read as part of the block.
- `read_grandfathered`, which blames every line holding an unlisted reference, a handed line
  included. A handoff is committed whole, so its lines share one commit and the verdict is the same.
- Pins and symbols: a pin in a frozen record is printed and never red, and the symbol reader reads
  no fenced line.
- `run_pin`, which still rewrites a handed line of a file it is aimed at. Nothing directs it at a
  handoff, since no red names one.

### Inventory

| Identifier | Kind | Graded by |
|---|---|---|
| `derive_handed_lines` | Python function | `lexicon naming predicates` |
| `read_handed_lines` | Python function | `lexicon naming predicates` |
| `load_roles_lib` | Python function | `lexicon naming predicates` |
| `positional-handed` | fixture plant of `gov_tag.py` | ungraded: no naming cell declares plants |

Each function name was graded by `python tools/lexicon/lexicon.py --suggest <name> --as py.function`,
which printed `OK` for all three.

### Migration

`memory/project/positional-refs.txt` loses its twelve stale rows through `positional.py shrink`, the
list's one writer of removals (PINNED count, measured at `dfd4027dd`). Reverting the unit's commit
restores them with the code that made them stale. No other record changes.

### Rollout

The skip is on with the unit: it only removes reds and stale rows, and the summary counts it.

### Files touched (estimate)

- `tools/playbook/positional.py`
- `tools/playbook/gov_tag.py`
- `tools/playbook/tag_index.py`
- `tools/playbook/edge_grammar.py`
- `tools/playbook/README.md`
- `help/tags.md`
- `memory/project/positional-refs.txt`
- `memory/map/generated/symbols.json`, re-rendered by the codebase map's generator with
  `derive_handed_lines`, `read_handed_lines` and `load_roles_lib` added and no other artifact moved:
  the freshness assertion of the `codebase-map coverage + freshness` leg, which the pre-commit hook
  runs, reds a stale one.

### Alternatives rejected

- Skipping every fenced line of a handoff, the symbol reader's rule. A `cmd:` block's own lines and a
  typed input's fence would go ungraded, and neither has a source in the tree.
- Skipping every line of a handoff. A citation the order authors outside every handed block would go
  ungraded, which brief item 2 forbids.
- Reading the work-order door's population glob in `tools/playbook/doors.toml`. The register says no
  filename glob tells a handoff from a brief (`tools/playbook/doors.toml@dd9cb259:10-11`), and the
  marker is the witness either way.
- A handed-block reader in `tools/roles/roles_lib.py`. No roles reader would call it, so it would be
  scaffolding there, and it would put the roles kit's slow suites on this unit. The reader composes
  the roles kit's own primitives, so the grammar's regexes and its fence walker stay single-sourced.
  A second Python reader of handed blocks extracts it there.
- Pinning or editing the four handoffs. A pin rewrites the task section, so the marker's task sha no
  longer matches and the next handoff's `Framed by:` line names a sha the file no longer has.
- Widening the four rows into the list, as the six aKeptRoute handoffs were. Each copy would keep a
  row forever, and every later handoff of a red brief would need one.

## 5. Production-readiness checklist

- security — no new write path or surface. The arm reads tracked files it already reads, and the
  shrink removes rows through the list's own writer.
- perf / scale — `read_handed_lines` reads only prompt-folder files holding a hit, PINNED at
  `dfd4027dd`: 479 files, 188 of them holding the marker text, PINNED. Both readers call it once.
  The `positional (the citation check alone)` leg's ceiling is unchanged.
- error / empty / loading states — no candidate path: nothing is read and the roles kit is not
  loaded. A handoff with no roles kit: a `TagError` refusal naming `roles_lib.py`, exit 2. An
  unreadable file: left out, read as no handoff.
- observability — one `positional — handed:` line per skipped copy, naming the record it came from,
  and a `handed copies` count in the summary, so an empty skip reads as 0 and never as coverage.
- risks — a listed row whose only occurrences are handed copies goes stale; the shrink of S6 drops
  the twelve such rows, and §4 says what the builder does if it drops more.
- testing — the plant `positional-handed` and its selftest rows; the probes of §6 run the unit's
  functions over the real tree.
- migration — the twelve rows, §4 "Migration".
- user docs — `help/tags.md`, `tools/playbook/README.md`.

## 6. Acceptance criteria

The probes run from the repository root at the unit's commit. `P` is a `python -c` that puts
`tools/playbook` on `sys.path`, imports `positional` and `tag_index`, sets `root` to the repository
root, and prints the stated expression. `FOUR` is the four handoffs of §4 "What reds today", by path.
`<cite n>` and `<M9>` are as §4 "The plant" defines them.

- **AC1** — When `P` prints, for each path of `FOUR`,
  `sorted(positional.read_handed_lines(root, [path], "memory")[path])`, the list holds line 195 for a
  prompt-writer handoff and line 131 for a spec-writer handoff, and each maps to its unit's brief,
  `memory/builds/dFreeFlow/prompts/2026-12-14-prompt-TOOL-dFreeFlow-13-brief.md` or its `-14-` twin. And
  `P` printing the rows of `positional.read_file_line_rows(root, "memory") |
  positional.read_section_rows(root)` whose path is in `FOUR` prints `[]`.
  Red when: the reader does not walk into a `cmd:` block, so the two prompt-writer handoffs keep their
  row, as a scratch reader without step 5 did at writing.
  figure: lines 195 and 131 are PINNED, read at `dfd4027dd` from the handoffs' blobs.
- **AC2** — When `git diff --stat 7df155b76 HEAD -- memory/builds/dFreeFlow/prompts/` runs at the
  unit's commit, it names none of the four handoffs of `FOUR`.
  Red when: a handoff was edited to clear its row.
- **AC3** — When `P` prints the listed rows of
  `positional.read_list(root, positional.derive_list_path(root, "memory"))` whose path ends
  `-revision-brief.md`, `-revision-2-brief.md` or `-revision-3-brief.md` and that the tree measurement
  `positional.read_file_line_rows(root, "memory") | positional.read_section_rows(root)` lacks, it
  prints `[]`, and the set of those listed rows is not empty.
  Red when: the skip reads a record with no marker as a handoff and drops the source's own rows.
- **AC4** — When `git diff HEAD~1 HEAD -- memory/project/positional-refs.txt` runs at the unit's
  commit, it removes exactly the twelve rows of §4 "The list's stale rows", each naming one of the six
  aKeptRoute handoffs, and adds none. And `P` printing `set(positional.read_list(root,
  positional.derive_list_path(root, "memory"))) - (positional.read_file_line_rows(root, "memory") |
  positional.read_section_rows(root))`, the arm's stale set, prints `set()`.
  Red when: the shrink is not run, so the twelve rows are stale and the arm reds under `shrink-only`.
  figure: the twelve is PINNED, measured at `dfd4027dd`; the probe re-derives the stale set.
- **AC5** — When `python tools/playbook/gov_tag.py --fixture --plant positional-handed` runs, it
  exits 1 and prints every line of the ten rows §4 "The plant" lists: the five unlisted lines, the
  three handed lines of `H`'s lines 12 and 25, the summary's `3 handed copies`, and
  `the handoff's rows: <cite 2>, <cite 3>`.
  Red when: the skip is absent, so the plant's rows line names `<cite 1>` and `<M9>` too; or the
  skip takes the whole handoff, so `<cite 3>` is not unlisted; or a file with no marker is skipped,
  so `F` is not unlisted; or the nested block is not walked, so line 25 is not handed.
- **AC6** — When `P` replaces `policy_value.resolve_kit_dir` with a function raising `LookupError`
  and clears the cache of `tag_index.load_roles_lib`, `positional.read_handed_lines(root, [h], "memory")`
  raises `tag_index.TagError` naming `roles_lib.py`, where `h` is the `-13-2` handoff of `FOUR`. And
  `positional.read_handed_lines(root, [g], "memory")` returns `{}`, where `g` is
  `memory/guides/BUILD-METHOD.md`.
  Red when: a missing roles kit reads as no handoff and the copies come back as reds with no word, or
  a path that is no handoff loads the roles kit.
- **AC7** — When `git grep -n 'resolve_kit_dir("roles", "roles_lib.py"' -- tools/playbook/` runs, it
  prints one line, in `tools/playbook/tag_index.py`; `git grep -n 'load_roles_lib()' --
  tools/playbook/edge_grammar.py tools/playbook/positional.py` prints a line in each; and `P`
  printing `edge_grammar.read_handoff_edges(text, path)` over the `-13-2` handoff's text prints one
  `serves` edge whose targets are `TOOL-dFreeFlow-13` and `dFreeFlow`.
  Red when: the reach is copied a second time, or the moved reach changes the edges.
- **AC8** — When `git grep -n 'positional — handed' -- tools/playbook/positional.py
  tools/playbook/README.md help/tags.md` runs, each file prints at least one line, and
  `git grep -n 'graded nowhere' -- tools/playbook/README.md help/tags.md` prints a line in each.
  Red when: a page does not state the skip, or does not state that a copy of a record the tree does
  not hold, the card's, is graded nowhere.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `positional (the citation check alone)` · `tags (the resolver's checks)` · `edges (every declared edge parses, is registered and resolves)` · `tags positional selftest` · `policy fixtures` · `recall floor` · `recall floor arms` · `docs`

`positional (the citation check alone)` and `tags (the resolver's checks)` run the arm over the tree:
the brief's testing criterion, red on the four handoffs at `7df155b76` and green on them after.
`edges (every declared edge parses, is registered and resolves)` reads every handoff marker through
the moved reach. `tags positional selftest` holds the new rows. `policy fixtures` is the leg whose
guard names `tools/playbook/gov_tag.py`, `tools/playbook/positional.py`,
`tools/playbook/tag_index.py` and `tools/playbook/edge_grammar.py`. The two self-test legs run outside
any pass; the close runs the playbook kit's `positional.py --selftest` directly, as the brief's gates
say. `recall floor` and `recall floor arms` are the legs whose guard names
`memory/project/positional-refs.txt`, which the shrink writes; `recall floor arms` is a held self-test
and is not run. `docs` grades the pages.

New arm: tools/playbook/positional.py · covers AC5 · the plant `positional-handed`'s ten `SELFTEST_ROWS` rows; red with `read_handed_lines` returning `{}` (rows 6 to 10 fail), and red with every line of a handoff skipped (rows 3 and 4 fail) · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the promotion brief `2026-12-14-prompt-TOOL-dFreeFlow-15-brief`,
  grounded at `dfd4027dd`, whose tools equal `7df155b76`'s.
- rev-2 · 2026-12-14 · §4 Files touched · folds `2026-12-14-build-TOOL-dFreeFlow-15-deviation-14`
  (additive): the list gains `memory/map/generated/symbols.json`, which the pass re-renders with the
  functions S1, S2 and S3 add. No criterion's observation moves.

## 10. Reuse audit

The seams this unit extends: `tools/roles/roles_lib.py#extract_unfenced_marker`, the one reader of a
file's own marker; `tools/roles/roles_lib.py#read_unfenced_lines` and
`tools/roles/roles_lib.py#FACT_RE`, the handed block's walker and fact grammar;
`tools/playbook/tag_index.py#load_memory_tree`, the shape of a cached sibling-kit reach, beside which
the roles reach becomes a factory at its second instance, the first being
`tools/playbook/edge_grammar.py#read_handoff_edges`; and the two population readers the arm already
has. `python tools/codebase-map/reuse_lookup.py "handed block fenced fact line record key skip
citation rendered handoff marker"` ranked generic `key`, `records` and `skip` names and memory-tree's
`unfenced_lines`; `python tools/codebase-map/reuse_lookup.py "read unfenced lines gov handoff marker
work order fact line fence content"` ranked generic `read_*` names. Neither found a Python reader of a
handed block's lines from a committed file: the extents of `tools/roles/handoff.py#derive_block_extents`
are built at render from the block list, and the spawn guard's block reader is JavaScript in another
kit. That is why `derive_handed_lines` is new.
Recall terms used: handed block fenced fact line record key skip citation rendered handoff marker;
read unfenced lines gov handoff marker work order fact line fence content.
