# TOOL-dWellOiledMachine-991 — the roles kit's shape-fill verb: `handoff.py shape-line <head> --doc <path> --field <name>=<value>...`

**Status:** CLOSED · rev-1 · 2026-12-16 · node a · Tier-2 · base e8d881ae · streams tooling · order 58 · closes TOOL-dBoundRoles-116
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-991-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-991-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-991-deviation-1628.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-991-deviation-1628.md) | deviation | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-991-1-prompt-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-991-1-prompt-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-991-2-spec-writer.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-991-2-spec-writer.md) | log | — |
| [2026-12-16-prompt-TOOL-dWellOiledMachine-991-adopt-brief.md](../prompts/2026-12-16-prompt-TOOL-dWellOiledMachine-991-adopt-brief.md) | journal | — |
| [2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md](../reviews/2026-12-19-review-TOOL-dWellOiledMachine-1-closing-diff-round1.md) | diff-review | TOOL-dWellOiledMachine-1 TOOL-dWellOiledMachine-2 TOOL-dWellOiledMachine-3 TOOL-dWellOiledMachine-4 TOOL-dWellOiledMachine-5 TOOL-dWellOiledMachine-6 TOOL-dWellOiledMachine-7 TOOL-dWellOiledMachine-8 TOOL-dWellOiledMachine-9 TOOL-dWellOiledMachine-10 TOOL-dWellOiledMachine-11 TOOL-dWellOiledMachine-12 TOOL-dWellOiledMachine-13 TOOL-dWellOiledMachine-14 TOOL-dWellOiledMachine-15 TOOL-dWellOiledMachine-16 TOOL-dWellOiledMachine-17 TOOL-dWellOiledMachine-18 TOOL-dWellOiledMachine-19 TOOL-dWellOiledMachine-20 TOOL-dWellOiledMachine-21 TOOL-dWellOiledMachine-22 TOOL-dWellOiledMachine-23 TOOL-dWellOiledMachine-24 TOOL-dWellOiledMachine-25 TOOL-dWellOiledMachine-26 TOOL-dWellOiledMachine-27 TOOL-dWellOiledMachine-28 TOOL-dWellOiledMachine-29 TOOL-dWellOiledMachine-30 TOOL-dWellOiledMachine-31 TOOL-dWellOiledMachine-32 TOOL-dWellOiledMachine-33 TOOL-dWellOiledMachine-34 TOOL-dWellOiledMachine-35 TOOL-dWellOiledMachine-36 TOOL-dWellOiledMachine-37 TOOL-dWellOiledMachine-38 TOOL-dWellOiledMachine-39 TOOL-dWellOiledMachine-40 TOOL-dWellOiledMachine-41 TOOL-dWellOiledMachine-42 TOOL-dWellOiledMachine-43 TOOL-dWellOiledMachine-44 TOOL-dWellOiledMachine-45 TOOL-dWellOiledMachine-46 TOOL-dWellOiledMachine-47 TOOL-dWellOiledMachine-48 TOOL-dWellOiledMachine-49 TOOL-dWellOiledMachine-50 TOOL-dWellOiledMachine-51 TOOL-dWellOiledMachine-52 TOOL-dWellOiledMachine-53 TOOL-dWellOiledMachine-54 TOOL-dWellOiledMachine-55 TOOL-dWellOiledMachine-56 TOOL-dWellOiledMachine-57 TOOL-dWellOiledMachine-58 TOOL-dWellOiledMachine-59 TOOL-dWellOiledMachine-60 TOOL-dWellOiledMachine-61 TOOL-dWellOiledMachine-63 TOOL-dWellOiledMachine-64 TOOL-dWellOiledMachine-65 TOOL-dWellOiledMachine-66 TOOL-dWellOiledMachine-67 TOOL-dWellOiledMachine-68 TOOL-dWellOiledMachine-69 TOOL-dWellOiledMachine-70 TOOL-dWellOiledMachine-71 TOOL-dWellOiledMachine-72 TOOL-dWellOiledMachine-73 TOOL-dWellOiledMachine-74 TOOL-dWellOiledMachine-75 TOOL-dWellOiledMachine-76 TOOL-dWellOiledMachine-77 TOOL-dWellOiledMachine-78 TOOL-dWellOiledMachine-79 TOOL-dWellOiledMachine-80 TOOL-dWellOiledMachine-81 TOOL-dWellOiledMachine-82 TOOL-dWellOiledMachine-83 TOOL-dWellOiledMachine-84 TOOL-dWellOiledMachine-85 TOOL-dWellOiledMachine-86 TOOL-dWellOiledMachine-87 TOOL-dWellOiledMachine-88 TOOL-dWellOiledMachine-89 TOOL-dWellOiledMachine-90 TOOL-dWellOiledMachine-91 TOOL-dWellOiledMachine-92 TOOL-dWellOiledMachine-93 TOOL-dWellOiledMachine-94 TOOL-dWellOiledMachine-95 TOOL-dWellOiledMachine-96 TOOL-dWellOiledMachine-97 TOOL-dWellOiledMachine-98 TOOL-dWellOiledMachine-99 TOOL-dWellOiledMachine-100 TOOL-dWellOiledMachine-101 TOOL-dWellOiledMachine-102 TOOL-dWellOiledMachine-103 TOOL-dWellOiledMachine-104 TOOL-dWellOiledMachine-105 TOOL-dWellOiledMachine-106 TOOL-dWellOiledMachine-107 TOOL-dWellOiledMachine-108 TOOL-dWellOiledMachine-109 TOOL-dWellOiledMachine-110 TOOL-dWellOiledMachine-111 TOOL-dWellOiledMachine-112 TOOL-dWellOiledMachine-113 TOOL-dWellOiledMachine-114 TOOL-dWellOiledMachine-115 TOOL-dWellOiledMachine-116 TOOL-dWellOiledMachine-117 TOOL-dWellOiledMachine-118 TOOL-dWellOiledMachine-119 TOOL-dWellOiledMachine-120 TOOL-dWellOiledMachine-121 TOOL-dWellOiledMachine-122 TOOL-dWellOiledMachine-123 TOOL-dWellOiledMachine-124 TOOL-dWellOiledMachine-125 TOOL-dWellOiledMachine-126 TOOL-dWellOiledMachine-127 TOOL-dWellOiledMachine-962 TOOL-dWellOiledMachine-964 TOOL-dWellOiledMachine-965 TOOL-dWellOiledMachine-966 TOOL-dWellOiledMachine-967 TOOL-dWellOiledMachine-968 TOOL-dWellOiledMachine-969 TOOL-dWellOiledMachine-970 TOOL-dWellOiledMachine-971 TOOL-dWellOiledMachine-972 TOOL-dWellOiledMachine-973 TOOL-dWellOiledMachine-974 TOOL-dWellOiledMachine-975 TOOL-dWellOiledMachine-976 TOOL-dWellOiledMachine-977 TOOL-dWellOiledMachine-978 TOOL-dWellOiledMachine-979 TOOL-dWellOiledMachine-980 TOOL-dWellOiledMachine-981 TOOL-dWellOiledMachine-982 TOOL-dWellOiledMachine-984 TOOL-dWellOiledMachine-990 TOOL-dWellOiledMachine-992 TOOL-dWellOiledMachine-993 |

<!-- /gen:spec-records -->

## 1. Goal

TOOL-dWellOiledMachine-26 S2 fills the charter fence's `step —` shape through a roles-kit verb run as
a bounded subprocess, and its §8 F5 (owner, 2026-10-29) chose that verb over a second filler or a
sibling import. The verb was never built, so unit 26's builder handed the unit back on 2026-12-16.
This unit builds it, ahead of unit 26, as a thin CLI over the two functions that already read and
fill a shape, and closes the ask TOOL-dBoundRoles-116.

## 2. Scope (IN)

- **S1** — The filler, `print_shape_line(head, doc, given)` in `tools/roles/handoff.py`. It reads the
  doc through `lib.load_text`, its fence through `lib.extract_microformat_shapes`, and the shape keyed
  by `head`. It cuts or opens each optional group as §8 F1 resolves (§4 "Optional groups"), checks the
  given names against the shape's placeholders, fills the result through `render_shape_line`, and
  writes the line and a line break to stdout as UTF-8 bytes. Each refusal is a `RolesError` holding
  §4's text, raised before anything is printed. Observed by AC1, AC2, AC3, AC4, AC5, AC6, AC7, AC8.
- **S2** — The verb. `main` gains the `shape-line` subparser: a positional `head`, a required
  `--doc`, and `--field` repeated by `append`. It runs right after the `check-return` branch and
  before the git toplevel read, since it reads no repository, conf, charter or role index. A `--field`
  with no `=`, an empty name or an empty value, or a name given twice, is a usage refusal through
  `ap.error`, exit 2. A `RolesError` from S1 prints `handoff: <text>` on stderr and exits 2. Observed
  by AC1, AC6, AC7, AC9.
- **S3** — The kit's words. The usage block of `tools/roles/handoff.py`'s docstring gains the form.
  A verb paragraph, the exit-code paragraph and the WHAT THIS DOES NOT CHECK paragraph each state it,
  and `help/roles.md` names it (§4 "The help page"). Observed by AC10.
- **S4** — The symbol map. `memory/map/generated/symbols.json` is re-rendered with
  `python tools/codebase-map/gen_map.py --write` in the build's commit, since S1 adds a function.
  Observed by AC11.

## 3. Non-goals (OUT)

- No change to any other `handoff.py` verb. `render_shape_line` and `extract_microformat_shapes`
  keep their signatures and their bodies; `agents` prints the lines it prints at the base.
- No grading of the shape's own grammar. `tools/check-microformats.sh` grades the fence; this verb
  fills what the fence holds.
- No fill of a repeated tail. A definition ending in ` …`, `gates`' at the base, is filled as
  `render_shape_line` fills it: each `<leg>` takes the one value given and the `…` prints as written.
  WHAT THIS DOES NOT CHECK states it.
- No flag that selects a group holding no placeholder, such as `merged`'s `[ · post-merge gates
  GREEN]` (§8 F1).
- No fixture case in `tools/roles/adopt-roles.test.sh`. The brief names three files, and the §6
  probes are direct.
- No edit to spec 26, which a sibling spec pass revises, and no write in dBoundRoles' folder.
  TOOL-dBoundRoles-116 is closed by this spec's `closes` verb.

### Edges

- **hands-off** `TOOL-dWellOiledMachine-26` — `handoff.py shape-line`, which its S2 runs as a bounded subprocess to fill the fence's `step —` shape, cutting the printed list marker itself
- **consumes-from** external — the roles kit's landed `extract_microformat_shapes`, `render_shape_line` and `load_text` (TOOL-aOrientedCast-20, TOOL-aOrientedCast-25)

## 4. Design

### Evidence

- `extract_microformat_shapes(text)` returns `{head: definition}` for each ``- `<definition>` `` line
  between the first `<!-- microformats -->` line and the first `<!-- /microformats -->` line, keyed
  by the text before the first ` — `. It returns `{}` when either marker is absent or the closer
  comes first (`tools/roles/roles_lib.py#extract_microformat_shapes`).
- `render_shape_line(definition, fields)` returns `- ` plus the definition with each `<name>`
  replaced by `fields[name]`, a ` · ` inside a value made `, ` and a line break a space. It raises
  `RolesError` on a placeholder the dict lacks, in text naming `handoff.py agents`
  (`tools/roles/handoff.py#render_shape_line`). Its placeholder pattern is `SHAPE_FIELD_RE`,
  `<([^<>]+)>`, so a name is the whole text between the brackets, `item tag|none` included.
- Neither function decides an optional group. `render_shape_line` fills a placeholder inside
  `[ · …]` like any other and prints the brackets as written. The charter's `[grammar]` rule says
  `[ · …]` marks an optional trailing field and never appears in an emission
  (`coding-governance-agents.template.md@aa3217ed:75`). The hooks kit's reader takes a group as the
  run from `[ · ` to the first `]` after it, each group optional on its own, so the link
  `[<name>](<path>)` in `agent` is no group (`tools/hooks/format-guard.js#buildShapeRegex`).
- `lib.load_text(path)` raises `RolesError` reading `<path>: cannot be read — <reason>` on any
  `OSError` (`tools/roles/roles_lib.py#load_text`).
- `print_agent_lines` writes its lines as UTF-8 bytes through `sys.stdout.buffer`
  (`tools/roles/handoff.py#print_agent_lines`). Probed at the base: printing the filled `merged`
  line through `print` on this node's console raises `UnicodeEncodeError` on `→` (PINNED,
  2026-12-16).
- `main` handles `check-return` before the git toplevel read, and `owner-question` maps its
  `RolesError` to exit 2 (`tools/roles/handoff.py#main`).

### Optional groups

The pattern `SHAPE_GROUP_RE`, `\[ · [^\]]*\]`, finds each group as the hooks kit's reader finds it.
For each group, by §8 F1 (a):

| The group's placeholders | `--field` gives | Result |
|---|---|---|
| one or more | every one | kept, its `[` and `]` cut |
| one or more | none | cut whole |
| one or more | some | refused, naming the absent ones |
| none | — | cut whole |

The required fields are the placeholders left outside every group. A given name is checked against
every placeholder of the definition, inside groups and out.

### Refusals

Checked in this order; each prints `handoff: <text>` on stderr, prints nothing on stdout, and exits
2. A list is comma-joined in definition order.

| Case | Text |
|---|---|
| doc unreadable | `<doc>: cannot be read — <reason>`, `load_text`'s own |
| no shape in the doc | `<doc> holds no micro-format fence defining a shape, so no line can be filled` |
| head undefined | ``<doc>'s micro-format fence defines no `<head>` shape; its heads are <heads>`` |
| field not in the shape | ``the `<head>` shape of <doc> names no field <name>; its fields are <fields>`` |
| group given in part | ``the `<head>` shape's optional group `<group>` takes its fields together, and --field gives no <names>`` |
| required field absent | ``the `<head>` shape of <doc> needs --field for <names>`` |

The last check makes `render_shape_line`'s own raise unreachable from this verb, so its
`handoff.py agents` text is never shown here.

### The filled lines

```text
$ python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item tag|none=none"
- next — none
$ python tools/roles/handoff.py shape-line merged --doc AGENTS.md --field branch=b --field sha=abc1234
- merged — --no-ff b → main · abc1234
```

The `- ` stays: the line is the fence's emission shape, and unit 26's S2 cuts the marker itself.
The values are this tree's fence at the base (PINNED, 2026-12-16).

### The help page

`help/roles.md` gains one bullet after the `handoff.py run-state` bullet under "What each agent
line tells you". It names `handoff.py shape-line <head> --doc <path> --field <name>=<value>` as a
bare span, as the page names `handoff.py run-state`. It says a script printing one of the charter's
shapes passes the head keyword, the doc, and one field per placeholder spelled as between the angle
brackets. It says an optional `[ · …]` group prints only when every field in it is given, and that a
missing doc, an undefined head, an unknown field or a left-out one is refused, exit 2, naming it. The
span does not open with `python`, so the docs leg's verb rows, which declare only `render` and
`roster` for `handoff.py`, test none of it (`tools/govkit/usage.toml`).

### Inventory

| Minted | Kind | Lexicon cell |
|---|---|---|
| `print_shape_line` | function, `handoff.py` | `print`, OK |
| `SHAPE_GROUP_RE` | constant, `handoff.py` | none declared |
| `shape-line` | verb of `handoff.py` | none |
| `--doc`, `--field` | flags of `handoff.py shape-line` | none |

The function's verdict is `python tools/lexicon/lexicon.py --suggest print_shape_line --as
py.function` at the base; the constant's cell `py.constant` is undeclared there.

### Migration

None. It is a new read path, and no verb's output moves.

### Files touched (estimate)

- `tools/roles/handoff.py` — S1, S2, S3
- `help/roles.md` — S3
- `memory/map/generated/symbols.json` — S4

### Alternatives rejected

- **Catch `render_shape_line`'s `RolesError` for the absent field.** Its text names `handoff.py
  agents` as the deriver, which is wrong here, and changing the text moves the `agents` verb's words.
- **Print the line without the `- ` marker.** The fence's emission is a list item, and spec 26 S2
  already cuts the marker on its side.
- **Resolve the doc against the repository root.** The verb reads no repository, and spec 26 S2
  passes the governing doc's own path, so a relative path is opened against the working directory.

## 5. Production-readiness checklist

- security — a read-only path. The doc is opened as given and only its fence's definitions and the
  caller's own values reach stdout. Nothing is written, and no value is joined to a path.
- perf / scale — one file read and one regex pass per call.
- error / empty / loading states — the six refusals of §4 "Refusals" and the usage refusals of S2,
  each exit 2 with nothing on stdout.
- observability — each refusal is one `handoff: ` stderr line naming its doc, head or field.
- risks — the group grammar now has two readers, the hooks kit's JavaScript and `SHAPE_GROUP_RE`,
  and nothing compares them. Both cut a group at its first `]`, and no definition at the base holds
  one inside a group. WHAT THIS DOES NOT CHECK states it.
- testing — the direct probes of §6; no suite case is added (§3).
- migration — none, §4 "Migration".
- user docs — `help/roles.md`, §4 "The help page".

## 6. Acceptance criteria

The `step` criterion below reads one scratch doc. A builder writes it with this script, passing a
fresh file under the scratchpad as `<scratch>/fence.md`:

```sh
printf '%s\n' '<!-- microformats -->' \
  '- `step — <build> · <step> · <item> · <role> · <why> · writes <set>`' \
  '<!-- /microformats -->' > "$1"
```

Every command runs at the repository root.

- **AC1** — When `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item tag|none=none"`
  runs, stdout is exactly `- next — none` and a line break, and it exits 0.
  Red when: a group prints with its brackets or its placeholders, or the line is written through
  `print` and fails on the console's code page.
  figure: PINNED — the `next` definition in `AGENTS.md` at base e8d881ae, read 2026-12-16.
- **AC2** — When the same command runs with `--field unit=TOOL-fx-1 --field actor=role:builder
  --field "instance key=k1" --field answer=act --field "reason=ready · now"` added, stdout is
  `- next — none · unit TOOL-fx-1 · actor role:builder · key k1 · act · ready, now`.
  Red when: a kept group keeps a bracket, or the ` · ` inside `reason` adds a field.
- **AC3** — When `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item
  tag|none=none" --field unit=TOOL-fx-1` runs, stdout is empty, stderr names `actor` and
  `instance key`, and it exits 2.
  Red when: the part-given group prints, or is cut with no refusal.
- **AC4** — When `python tools/roles/handoff.py shape-line merged --doc AGENTS.md --field branch=b
  --field sha=abc1234` runs, stdout is `- merged — --no-ff b → main · abc1234`, and it exits 0.
  Red when: `[ · post-merge gates GREEN]` or `post-merge` appears in the line.
- **AC5** — When `python tools/roles/handoff.py shape-line step --doc <scratch>/fence.md --field
  build=fx --field step=step.build --field item=item.build.unit --field role=gov-builder --field
  "why=unit TOOL-fx-1 · ready" --field set=tools/` runs, stdout is
  `- step — fx · step.build · item.build.unit · gov-builder · unit TOOL-fx-1, ready · writes tools/`.
  Red when: the verb reads only `AGENTS.md`, or the `why` value adds a field.
  fixture: the scratch doc above; the tree holds no `step` shape until unit 26 lands.
- **AC6** — When `python tools/roles/handoff.py shape-line next --doc nosuch.md --field "item
  tag|none=none"` runs, stderr reads `handoff: nosuch.md: cannot be read` and more, and it exits 2;
  and when the doc is `help/roles.md`, stderr names `help/roles.md` and `micro-format fence`, and it
  exits 2.
  Red when: a missing doc exits 1 as other `handoff.py` read refusals do, or a fenceless doc prints
  the head refusal.
- **AC7** — When `python tools/roles/handoff.py shape-line nosuch --doc AGENTS.md` runs, stdout is
  empty, stderr names `nosuch` and lists `next` among the heads, and it exits 2.
  Red when: an undefined head prints a line or exits 0.
- **AC8** — When `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field "item
  tag|none=none" --field colour=red` runs, stderr names `colour` and it exits 2; and when
  `python tools/roles/handoff.py shape-line next --doc AGENTS.md` runs with no field, stderr names
  `item tag|none` and it exits 2.
  Red when: an unknown field is ignored, or an absent one prints `render_shape_line`'s `handoff.py
  agents` text.
- **AC9** — When `python tools/roles/handoff.py shape-line next --doc AGENTS.md --field colour` runs,
  stderr names `--field` and it exits 2; and when `--field unit=a --field unit=b` is passed, it exits 2
  naming `unit`.
  Red when: a field with no `=` is read as an empty value, or the second `unit` silently wins.
- **AC10** — When `python tools/roles/handoff.py --help` runs, it lists `shape-line`;
  `python tools/roles/handoff.py shape-line --help` lists `--doc` and `--field`; and
  `grep -n "handoff.py shape-line <head>" tools/roles/handoff.py help/roles.md` prints at least one
  line from each file.
  Red when: the docstring or the help page omits the verb.
- **AC11** — When `python tools/codebase-map/gen_map.py --check` runs after the build's commit, it
  exits 0, and `grep -c '"id": "print_shape_line"' memory/map/generated/symbols.json` prints 1.
  Red when: the symbol map is not re-rendered with the new function.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `roles adopter self-test` · `docs` · `spawn-guard self-test` · `policy fixtures` · `unattended-build self-test` · `recall floor` · `recall floor arms`

No arm is added or moved. The legs above are the ones §4's estimate trips; each runs in the bar
once, after the build, and none is an acceptance observation.

## 8. Open questions

- **F1 — How does the verb take an optional `[ · …]` group?** The code decides no case:
  `render_shape_line` fills a group's placeholders as required and prints its brackets, and the
  charter's `[grammar]` rule says a group never appears in an emission. Options: (a) a group is kept,
  brackets cut, when every placeholder in it is given, cut when none is, and refused, exit 2, naming
  the absent ones when some are; a group holding no placeholder is cut, since no field selects it;
  (b) every placeholder is required, groups included, and each group's brackets are cut, so `next`
  needs all six fields; (c) a shape carrying any group is refused, exit 2. Option (c) fails the brief's
  `next` criterion, AC1. Option (b) cannot print the short `next — none` line the fence admits.
  Option (a) satisfies every criterion here and leaves one follow-up, a selector for a
  placeholder-free group, which no reader asks for. Recommendation: (a). RESOLVED (agent,
  2026-12-16, delegated): (a), by the build method's fork rule
  (`doc.build-method#m3-forks-the-decision-rule-and-the-limit-of-your-authority`), as
  `handoff.py owner-question --kind fork` answered `resolve` for this run.
  options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-16 · initial draft, by the brief 2026-12-16-prompt-TOOL-dWellOiledMachine-991-adopt-brief,
  after unit 26's builder handed rev-7 back on 2026-12-16 for want of the verb.

## 10. Reuse audit

The seams extended: `extract_microformat_shapes`, the roles kit's one fence reader, and
`render_shape_line`, its one filler, each called and neither copied; `lib.load_text` for the doc and
its refusal; and the UTF-8 stdout write `print_agent_lines` makes. The verb is the third thin read
CLI over landed functions in `handoff.py`, after `stage-rows` and `agents --json`
(TOOL-dWellOiledMachine-975). The reuse-scout record
`2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-b` names `render_shape_line` as the filler
and the `AGENTS.md` fence as the shape. The probe `python tools/codebase-map/reuse_lookup.py "a CLI
verb filling one micro-format fence shape by its head keyword from given fields"` ranked generic
names (`field`, `shape`, `read_head_sha`, `render_header`, `run_cli`, `run_kit_verb`), none of which
reads a fence or fills a shape, so no seam outside the roles kit fits. The group extent is the hooks
kit's `buildShapeRegex` rule, which is JavaScript and cannot be imported, so it is restated once as
`SHAPE_GROUP_RE` and §5 names the parity it lacks.

Recall terms used: `python tools/memory-recall/query.py "which roles verb fills one charter fence
shape by name from given fields" --terms "shape-line render_shape_line extract_microformat_shapes
micro-format fence head keyword optional group placeholder field step next"`
