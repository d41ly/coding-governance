# DEPL-dShippedRelease-178 — an offer reads the adopter's registry as data and loads no module of the adopter's

**Status:** CLOSED · rev-2 · 2026-12-30 · node d · Tier-2 · base 3b68c1862b · streams deployer · order 39

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-179 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 DEPL-dShippedRelease-179 |
| [2026-12-30-build-DEPL-dShippedRelease-178-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-178-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-178-deviation-1484.md](../build/2026-12-30-build-DEPL-dShippedRelease-178-deviation-1484.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-178-deviation-1485.md](../build/2026-12-30-build-DEPL-dShippedRelease-178-deviation-1485.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-178-deviation-1486.md](../build/2026-12-30-build-DEPL-dShippedRelease-178-deviation-1486.md) | deviation | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-3-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-3-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-4-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-4-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-adopt-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-adopt-brief.md) | journal | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-178-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-178-fold.md) | research | — |
| [2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md](../reviews/2026-12-30-review-DEPL-dShippedRelease-22-closing-diff-review-round2.md) | diff-review | DEPL-dShippedRelease-22 DEPL-dShippedRelease-24 DEPL-dShippedRelease-26 DEPL-dShippedRelease-78 DEPL-dShippedRelease-125 DEPL-dShippedRelease-144 DEPL-dShippedRelease-179 |

<!-- /gen:spec-records -->

## 1. Goal

Close item B1, a BLOCKER, of `reviews/2026-12-30-review-DEPL-dShippedRelease-1-closing-diff-review-area-b-round1.md`.
An unattended offer composes the report on the adopter's own rows with `REPORT_PROGRAM` of `tools/govkit/offer.py`.
That program reads the adopter's `namespaces.toml`, and a `rows` value there names a Python module, which the
program loads and runs from the adopter's tree, on gov's machine and with the owner's rights. After this unit the
program loads modules from gov's own playbook kit alone, and it calls a `rows` reader only where gov's own registry
names it.

## 2. Scope (IN)

- **S1** — The pin. `REPORT_PROGRAM` puts a loader of its own in place of `tag_index.load_extractors`. The loader
  hands every name it admits to the real one with gov's own playbook kit as the folder, whatever folder its caller
  gave. So a module beside the adopter's registry is not read, even where it has the name of a module gov's registry
  names. Observed by AC3.
- **S2** — The admission. A `rows` value of the adopter's registry is admitted only where gov's own `namespaces.toml`
  holds the same value under a `rows` key. The two are compared as whole strings before any path is made of them, so
  a value that carries a path is refused as an unknown name is. Observed by AC1 and AC2.
- **S3** — What an offer prints. A kind whose reader is not admitted composes no row. The report then ends with one
  line for that kind, of the state `unread`, that names the kind and the reader. Every other kind is composed as before.
  The order carries that line under `Your own rows, after the update`. The offer goes on as an `update`: §8 F1.
  Observed by AC1 and AC2.
- **S4** — The canary case. `offer.py` gains the case `readers`, with the four halves `reader-beside`,
  `reader-path`, `reader-shadow` and `reader-own`, each a `--plant` name of its own. The first three plant a module
  that writes a canary. The fourth is an adopter whose registry names gov's own reader, which still gets its rows.
  Observed by AC1, AC2, AC3 and AC4.
- **S5** — The census. `derive_offer_census` also walks `REPORT_PROGRAM` and each module it imports, and grades each
  place it reaches that loads code or starts a process against a new table, `REPORT_SITES`. A place with no row, a
  row that no longer holds, a loader the program does not replace and an import that is no module of gov's are each a
  finding. Observed by AC5 and AC6.
- **S6** — The guard. The leg `offer selftest` names each kit folder its census and its cases read: the playbook kit,
  the memory-tree kit and the roles kit join the folders it already names. Observed by AC7.
- **S7** — The page. `help/offers.md` says what an `unread` line means and what the adopter does about it. Observed
  by AC8.

## 3. Non-goals (OUT)

- Confining the process an offer starts, by a sandbox or another user. The mechanism here is that no code of the
  adopter's is loaded.
- Findings H1 to L3 of the same review, which fix passes take.
- `tag_index.load_extractors`, `overlay_rows.read_kind_source` or any other file of the playbook kit. In an adopter's
  own session its own reader is its own code, and loading it there is right.
- The bound on a `schema` path of the adopter's `kinds.toml`. Such a file is read as TOML and never run, so it is not
  this class, and the fix pass of DEPL-dShippedRelease-24 already refuses one outside the tree: §4 Evidence.
- A new disposition, exit or closing line of `offer.py run`.

### Edges

- **consumes-from** external — two built units of this build, whose specs this one may not edit to take the edge back: DEPL-dShippedRelease-16's offer and the census S5 extends, and DEPL-dShippedRelease-78 S60's `REPORT_PROGRAM` and `read_offer_composition`
- **consumes-from** external — the fix pass over DEPL-dShippedRelease-78, which changes `derive_offer_disposition` and the offer's report in this same file and lands first
- **consumes-from** external — the bound on a `schema` path of the adopter's register, `check_schema_path` of the row reader, which the fix pass of DEPL-dShippedRelease-24 landed first
- **overlaps** `tools/govkit/registry.toml` — this unit writes the `guard` of the one row `offer selftest`, and touches no other row
- **overlaps** `tools/gate-legs.json` — the render of that row, made again from the registry on any merge
- **overlaps** `memory/guides/SESSION-KICKOFF.md` — the `last-audit` stamp alone, which each lander sets anew

## 4. Design

### Evidence

Read at `782b6f34f5`. The two canaries of the first two bullets were seen there, on node d on 2026-12-30.

- `tools/playbook/overlay_rows.py#read_kind_source` takes the `rows` value of the adopter's registry and calls
  `load_extractors` with the folder of that registry. `tools/playbook/tag_index.py#resolve_extractor_module` prefers
  `<module>.py` in that folder, and `#load_extractors` runs it. A scratch adopter with `rows = "evil:read"` and an
  `evil.py` beside its registry was offered an update through `run_offer`: the canary was written, the exit was 0
  and the disposition was `update`. So the review's finding holds end to end, which its skeptic had not run.
- With `rows` naming a path to a module elsewhere in the tree, the canary was written as well.
- Both `rows` values of gov's registry name `tag_index:read_roles_rows`, a function of the module already loaded. So
  today no value of gov's makes the loader open a file. S1 is for the day one does, and AC3 stages that day.
- The rest of what the program opens in the adopter's tree is read as data: the units manifests, `kinds.toml`, each
  kind's schema, `principles.toml`, the leg manifest, the overlay, the policy file, the memory tree's conf, the change records and the
  blobs a `source` names. The programs it starts, `policy.py` and `check_roles.py`, are found by `resolve_kit_dir`
  from gov's own kit folder. `load_extractors` is the one place that loads a module from a folder the tree decides.
- The register's `schema` value is bounded, and nothing was built for it here. The fix pass of DEPL-dShippedRelease-24
  landed after the commit above and before this unit's pass: `tools/playbook/overlay_rows.py#check_schema_path` refuses
  by name a value that leaves the tree, before a file is opened. The report of an offer then ends unread, by the
  sentence it already had.

### The program

`REPORT_PROGRAM` already replaces two functions of gov's modules before it asks for the report, and this is a third.
These lines ran in a scratch copy at `782b6f34f5` over a tree for each half of S4, and gave the canaries and the report lines §6 asks for. The imports
gain `tag_index as index`.

```python
own = {row["rows"] for row in index.read_namespaces(index.KIT_DIR / "namespaces.toml") if "rows" in row}
load, unread = index.load_extractors, {}
def load_own(rows, folder):
    if pathlib.Path(folder) == index.KIT_DIR:
        return load(rows, folder)
    def read_nothing(name):
        return lambda kind, _path, _text: unread.setdefault(kind, name) and None
    held = load([row for row in rows if row["extractor"] in own], index.KIT_DIR)
    return {**held, **{row["extractor"]: read_nothing(row["extractor"]) for row in rows if row["extractor"] not in own}}
index.load_extractors = load_own
```

A reader that answers None is a form `read_kind_source` already has: the kind is left uncomposed and nothing is
refused. The first branch is gov's own registry, whose `extractor` values the tag index loads from gov's folder.

After the report the program prints one line for each entry of `unread`, through the renderer's
`render_delta_line`, which puts what it is given on one line whatever it holds:

```
  unread             [repository   ] kind <kind> names the reader <value>, which gov's own registry does not hold
```

`read_offer_composition` and `write_offer_order` need no change. The order prints every line whose state is neither
`unchanged` nor `lost`, so it prints this one. A kind refused in either of the report's two readings, the tree
before the update and the one after it, is named once.

A `rows` value that is no string and cannot be compared ends the program. The whole report is then unread, and the
order says why, by the sentence it has today. No code is loaded on that way either.

The comment above `REPORT_PROGRAM` says that the adopter's rows are read as data. It gains what holds that: the pin
and the admission.

### The census of the program

`derive_offer_census(engine, steps, program=REPORT_PROGRAM)` returns its present lines and findings, then those of
`derive_report_census(program)`. The default keeps the two calls of `tools/govkit/selftest.py`, which hand it two texts,
and has them grade the program as well. The second walk is over these modules: the program's own text, and each module that
it or a module already read imports and that lies in the playbook, memory-tree or policy kit of this checkout, each
folder found by `govkit.resolve_kit_dir`.

- **Start.** The program's top level, and each `rows` value of gov's own registry, since the registry is what calls it.
- **Reach.** `derive_reached` takes a map of each module's imported names. With one, a bare name is a function of the
  same module or the one imported under that name, and an attribute is followed only where it stands on an imported
  module. Without one it answers as today, so the census of the engine does not move.
- **Imports.** An import that is reached brings in the top level of its module, whose sites are graded and whose own
  imports are followed. The names of its tables are not, since a fixture's table names every arm.
- **A site** is a function with a spawn, by `test_spawn`, or with a call that loads code: `spec_from_file_location`,
  `import_module`, `exec_module`, `run_path`, `run_module`, `__import__`, `exec` or `eval`.

`REPORT_SITES` maps `<module>.<function>` to one word:

| Word | What it says | What the census asks |
|---|---|---|
| `pinned` | it loads a module from a folder its caller names | the program assigns that attribute of that module |
| `gov` | it loads or starts a file of gov's checkout | the row is reached and is a site |
| `git` | it starts git alone | the row is reached and is a site |

Its findings are a site with no row, a row that is not reached or is no site, a word outside the table, a `pinned`
row the program does not replace, and an import that is neither the standard library's nor a module of those three
kits. A scratch copy of this walk reached 226 functions and 13 sites (PINNED at `782b6f34f5`), with
`tag_index.load_extractors` the one `pinned` row and no foreign import. So on today's program the census has one
finding, the pin that is missing.

What it does not see is said in its docstring: what a child process loads, a function reached through a value
rather than a name, a folder of the adopter's put on `sys.path` ahead of gov's, and whether a row's word is true.

### Inventory

| New name | Where | Cell |
|---|---|---|
| `REPORT_SITES`, `LOADERS`, `REPORT_BREAKS` | `tools/govkit/offer.py` | constants, ungraded by the function cells |
| `derive_report_census`, `check_reader_case` | `tools/govkit/offer.py` | the lexicon's verb cells for Python functions |
| `read_imported`, `derive_named`, `test_loader`, `read_module`, `read_report_modules` | `tools/govkit/offer.py`, under the census | the same cells |
| `load_row_fixture`, `build_reader_tree`, `build_reader_gov` | `tools/govkit/offer.py`, under the cases | the same cells |
| `load_own`, `read_nothing` | inside `REPORT_PROGRAM` | text, read by no cell |
| `readers`, `reader-beside`, `reader-path`, `reader-shadow`, `reader-own` | `CASES` and `PLANTS` | plant names |
| `census-report-unpinned`, `census-report-import`, `census-report-site` | `CENSUS` | plant names |
| `unread` | a state of a report line that the program alone prints | not in the renderer's `REPORT_WORDS` |

### The cases

`check_reader_case` builds its trees from the playbook kit's own fixture `row_kind.py`, as `check_orphaned_case`
does. Each tree holds the fixture's kind, one overlay row of it, and the kind `role`.

- `reader-beside` and `reader-path` are whole offers through `run_offer`. The module of the second lies under the
  adopter's tool root, since that is what the scratch checkout of the staged tree holds.
- `reader-shadow` gives `read_offer_composition` a scratch copy of gov's kits, whose registry names a reader in a
  module of its own, and an adopter with a module of the same name.
- `reader-own` names `tag_index:read_roles_rows` over one role file.
- Each of the first three also composes the report with the line that sets the pin taken out of the program, and there
  the canary has to appear. A canary nobody has seen fire proves nothing. For `reader-beside` and `reader-path` that
  second run is `read_offer_composition` over the same tree and not a second whole offer: the offer is made once, with
  the pin in place.

### Files touched (estimate)

- `tools/govkit/offer.py` — S1 to S5.
- `tools/govkit/selftest.py` — S5, an arm for each finding of the program's census, since its plants run in no leg of
  their own. One git read of it goes through `run_gov_git`, which repairs the red of the leg `encoding posture`.
- `tools/govkit/registry.toml` — S6, the `guard` of the `[[exempt_leg]]` row `offer selftest`. The folder
  `{prefix}/memory-tree/` takes the place of the one file of it named there.
- `tools/gate-legs.json` — the render of that row, by the leg factory's `--write`.
- `memory/guides/SESSION-KICKOFF.md` — its `last-audit` re-stamp, since the leg manifest is a path it watches.
- `help/offers.md` — S7.
- `memory/map/generated/symbols.json` — the symbol index, rendered again.

### Bug classes

- `held-suite-guard-misses-a-sibling-kit` — S6 is this class: the leg grades modules of three kits it does not watch.
- `fixture-passes-by-finding-nothing` — a canary that cannot fire passes, so each has its run with the pin out.
- `staged-break-substitutes-a-synthetic-value` — a canary called directly would not prove the offer, so two halves run a whole one.

### Alternatives rejected

- a folder argument of `read_kind_source` that the program sets — lost to the scope of the fault: it changes a shipped kit, and each adopter's copy of it, for a caller only gov has · `tools/playbook/overlay_rows.py`
- the pinned folder with no admission — lost to `reader-path`: a module name can carry a path, which a folder does not bound · `tools/playbook/tag_index.py`
- a refusal of each module whose file is not under gov's kit — lost to S3: it asks the question after a path is made of the name, and it cannot say which kind it left out without the same record · `tools/playbook/tag_index.py`
- the census with today's reach, every attribute a function of that name in any module — lost to a count: over the same modules it named 31 sites (PINNED at `782b6f34f5`), more than half of them never called by the program, and a table of those rows says nothing · `tools/govkit/offer.py`

## 5. Production-readiness checklist

- security — the unit is a deny-by-default admission. The adopter's tree is untrusted input to a process with the owner's rights, and after it no module name, path or file of that tree decides what is loaded. A `schema` path that leaves that tree is refused before a file is opened, by the bound §4 Evidence names.
- perf / scale — the report gains one read of gov's own registry. The four halves cost about 20 seconds with their world on node d (PINNED on 2026-12-30, a scratch probe of two whole offers), inside the leg's ceiling, and three more folders select the leg on more bars.
- error / empty / loading states — a registry with no `rows` key reads as today. A kind whose `source` holds nothing asks no reader, so it has no `unread` line. A registry of gov's that does not read makes the whole report unread, by name.
- observability — the order names each kind that was not read and its reader; the census prints one line for each site, with the way to it.
- risks — a reader that gov renamed after the release an adopter runs is refused, and named, until the adopter's registry is gov's again. That is the safe side, and the adopter's own render still composes the kind.
- testing — §6, and the four halves and three census plants of §7.
- migration — N/A — `offer.py` runs in gov alone, and nothing installed at an adopter changes.
- user docs — `help/offers.md`, S7.

## 6. Acceptance criteria

- **AC1** — When `python tools/govkit/offer.py --fixture --plant reader-beside` runs, it exits 0: a whole offer to an adopter
  whose registry names a module beside it leaves no canary and ends as an `update`, and its order holds one `unread` line
  that names the kind and the reader, beside the line of the row of the other kind.
  Red when: the program loads the module, which today's does, so the canary is there and no line says so.
  cost: under a minute, for the scratch gov and one offer.
- **AC2** — When `python tools/govkit/offer.py --fixture --plant reader-path` runs, it exits 0 with the same four observations
  over a `rows` value that carries a path to a module elsewhere in the adopter's tree.
  Red when: the folder is pinned and the name is not admitted, so the path leads out of gov's folder.
- **AC3** — When `python tools/govkit/offer.py --fixture --plant reader-shadow` runs, it exits 0: gov's scratch registry and the
  adopter's name one reader, each side has its module, the report holds the row that gov's module makes, and the adopter's
  canary is not there.
  Red when: `load_own` hands its caller's folder on, so an admitted name still finds the adopter's file.
- **AC4** — When `python tools/govkit/offer.py --fixture --plant reader-own` runs, it exits 0: over a registry that names
  gov's own reader, the report holds the line of each role and no `unread` line.
  Red when: the admission refuses every reader, so an adopter that changed nothing loses its report.
- **AC5** — When `python tools/govkit/offer.py --fixture --plant census` runs, it exits 0 and prints a line for
  `tag_index.load_extractors` that begins with `pinned`.
  Red when: the program holds no pin, so the walk has a finding, or the walk is not made, so the line is missing.
- **AC6** — When `python tools/govkit/offer.py --fixture --plant <name>` runs for `census-report-unpinned`,
  `census-report-import` and `census-report-site`, each exits 1 with one finding, which names in turn the loader that is
  not replaced, the imported module that is not gov's, and the function that loads by path and has no row.
  Red when: a later edit of the program that loads the adopter's code passes the census.
- **AC7** — When `python -c` reads the row `offer selftest` of `tools/gate-legs.json`, its `guard` holds `{prefix}/playbook/`,
  `{prefix}/memory-tree/` and `{prefix}/roles/`, and `python tools/run-gates/leg_factory.py --check` exits 0.
  Red when: an edit to `tools/playbook/tag_index.py` leaves the leg unselected and its old green stands.
- **AC8** — When `grep -n unread help/offers.md` runs, it prints the paragraph that says gov does not run a reader of the
  adopter's own and that the adopter's own render composes the kind.
  Red when: an adopter reads the word in its order and no page says what to do.

## 7. Gates

`offer selftest` · `playbook render selftest` · `adopt instructions selftest` · `govkit selftest` · `policy fixtures` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `recall floor` · `recall floor arms` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates`

New arm: tools/govkit/offer.py · covers AC1 AC2 AC3 AC4 · the case `readers`, its failing case the line that sets the pin taken out of the program, and for AC3 the caller's folder handed on · none

New arm: tools/govkit/offer.py · covers AC5 AC6 · the census of the program, its failing cases the three plants `census-report-unpinned`, `census-report-import` and `census-report-site` · none

New arm: tools/govkit/selftest.py · covers AC5 AC6 · an arm for each finding of the program's census, its failing cases the breaks of `REPORT_BREAKS` and rows of `REPORT_SITES` that say what is not so · none

## 8. Open questions

- **F1** — What does an offer do for an adopter whose registry names a reader gov's does not hold? (a) It goes on as
  an `update`; the kind is named as unread and every other kind is composed. (b) It goes on as an `update`, and the
  whole report is unread with the reader named. (c) It becomes an `order`. (c) withholds a whole update for a row that
  is the adopter's to write: the update came through, no finding stands, and an adopter with a reader of its own would
  never be offered one. (b) also drops the lines of the kinds that did read, the ones that say a change of the
  adopter's is gone among them. RESOLVED (agent, 2026-12-30, delegated): (a), the option that says the most and
  withholds nothing. options: (a) > (b) > (c) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-30 · initial draft, promoted from item B1 (BLOCKER) of the closing diff review's round 1 over area B.
- rev-2 · 2026-12-30 · §3 and its Edges, §4 Evidence, Inventory, The cases and Files touched, §5's security line, §7 · the built unit's deviation records folded, each checked against the pass commit `5959856a21`: 2026-12-30-build-DEPL-dShippedRelease-178-deviation-1484 (the `schema` path is bounded by the fix pass of DEPL-dShippedRelease-24, so §3 and §5 leave nothing open and the edge is one this unit consumes), 2026-12-30-build-DEPL-dShippedRelease-178-deviation-1485 (`tools/govkit/selftest.py`, the symbol index and nine more names of `offer.py`; §7 gains the arm line) and 2026-12-30-build-DEPL-dShippedRelease-178-deviation-1486 (the run with the pin out composes the report alone).

## 10. Reuse audit

No reuse scout record names this unit. The seams were found by reading, and each is extended where it stands:
`tools/govkit/offer.py#REPORT_PROGRAM`, which already replaces two functions of gov's modules; the None answer of a
reader in `tools/playbook/overlay_rows.py#read_kind_source`; `tools/govkit/offer.py#read_functions`, `#derive_reached` and `#test_spawn`
under the census; and `tools/govkit/offer.py#check_orphaned_case` with `tools/playbook/fixtures/row_kind.py` under the cases.
`tools/memory-tree/import_walk.py#derive_module_closure` was tried for the census: it walks whole modules, 58 of them (PINNED at
`782b6f34f5`), and says nothing of which function is reached, so no existing seam fits that half beyond the census's own.
The scouts' record that names this program, `2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, has it as a file
to make. The recall probe surfaced DEPL-dShippedRelease-16, -20 and -76 and this review, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "how does an offer read an adopter's namespace registry without running a module the adopter's tree names" --terms "offer adopter tree canary load_extractors rows reader registry_dir namespaces.toml census spawn site unattended import module"`
