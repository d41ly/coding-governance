# TOOL-dLinkedLibrary-50 — `dossier_move.py apply` takes the caller's build and unit, so an adopter's update can run it

**Status:** CLOSED · rev-3 · 2026-12-06 · node d · Tier-2 · base 5fede642 · streams tooling · order 11 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-26-build-TOOL-dLinkedLibrary-50-deviation-501.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-50-deviation-501.md) | deviation | — |
| [2026-12-06-build-TOOL-dLinkedLibrary-50-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dLinkedLibrary-50-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-50-1-prompt-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-50-1-prompt-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-50-2-spec-writer.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-50-2-spec-writer.md) | log | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-50-alignment-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-50-alignment-brief.md) | journal | — |
| [2026-12-06-prompt-TOOL-dLinkedLibrary-50-build-brief.md](../prompts/2026-12-06-prompt-TOOL-dLinkedLibrary-50-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-37-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->


## 1. Goal

The round-1 spec audit
(`memory/builds/dLinkedLibrary/reviews/2026-10-26-review-TOOL-dLinkedLibrary-1-spec-audit.md`) confirmed
finding **id 65 at HIGH**, report item **R14**. No other id shares the item.

`TOOL-dLinkedLibrary-19` landed `tools/codebase-map/dossier_move.py` with its build and unit as module
constants, `tools/codebase-map/dossier_move.py#BUILD` and `tools/codebase-map/dossier_move.py#UNIT`, and
its README makes `apply` every adopter's update step. In an adopter, `apply` creates a
`builds/dLinkedLibrary/build/` folder for its moved records, and then every `propose --build
dLinkedLibrary` refuses, there being no such build. Meanwhile the shipped `test_dossier_holds_no_prose`
reds every dossier still holding prose. Every adopter updating codebase-map gets a red map gate and no
working migration.

This unit makes the build and the unit required arguments of `plan` and `apply`, every record and
proposal written under the caller's build, and deletes both constants. It repairs
`TOOL-dLinkedLibrary-19` and builds one step after it (order 11).

## 2. Scope (IN)

- **S1** — The arguments. `python tools/codebase-map/dossier_move.py apply --build <slug> --unit <id>`
  and `plan --build <slug> --unit <id>`; both flags are required on both verbs. They are parsed with
  `required=True`, as `tools/memory-tree/reuse_entries.py#build_parser` parses `propose`'s, so a verb
  missing either exits 2 with the parser's line naming the missing flag, before
  `tools/codebase-map/map_lib.py#require_adopted_root` resolves any tree. `--fixture [--plant <case>]`
  is unchanged. `tools/codebase-map/dossier_move.py#main` today admits exactly `plan` and `apply` bare;
  the usage paragraph it prints from the module docstring spells both flags on both verbs. The
  constants `tools/codebase-map/dossier_move.py#BUILD` and `tools/codebase-map/dossier_move.py#UNIT`
  are deleted, with the docstring sentence naming them as this unit's constants. `plan` takes the flags
  too: it prints each part's destination record path, which names both, and its `to propose` lines
  read that unit's proposal records under that build.
  **Readers:** by name: `BUILD` and `UNIT` are read in `tools/codebase-map/dossier_move.py` alone, by
  `derive_paths`, `derive_move`, `read_seams`, `run_propose_call`, `write_fixture` and `check_plant`,
  the comment on `BUILD` and the docstring sentence naming them, each re-pointed by S2 and S5, and no other
  file (§4 Evidence) · by value: the bare `apply` call printed by the
  gate's remedy in `tools/codebase-map/test_codebase_map.py#test_dossier_holds_no_prose` and in its
  template `tools/codebase-map/test_codebase_map.template.py`, and the README bullet, each rewritten by
  S4; the dossier-shape sentence of `tools/codebase-map/gen_map.py#_README` names `{kit}/dossier_move.py
  apply` as the tool behind the shape, not a call to run, and stays. Observed by AC1.
- **S2** — Where it writes. The slug and the unit thread from `main` through
  `tools/codebase-map/dossier_move.py#run_plan` and `tools/codebase-map/dossier_move.py#run_apply` into
  every place that spells a constant today: `tools/codebase-map/dossier_move.py#derive_paths` (the build
  folder and the record's name), `tools/codebase-map/dossier_move.py#derive_move` (`**Serves:** research
  <unit id>`), `tools/codebase-map/dossier_move.py#read_seams` (the proposal-record glob) and
  `tools/codebase-map/dossier_move.py#run_propose_call` (`--build <slug> --unit <id>`). The memory root
  is the one `derive_paths` reads today, `MEMORY_ROOT` of the memory-tree kit's `.memory-tree.conf`
  through `tools/memory-tree/research_returns.py#read_conf`, `memory` where the key is blank or absent;
  `tools/memory-tree/reuse_entries.py#run_propose` reads the same key for the proposal record (§8 F2).
  So each moved record is `<memory root>/builds/<slug>/build/<date>-build-<unit id>-dossier-<feature>.md`.
  Both verbs refuse, exit 2, when `<memory root>/builds/<slug>/` is not a directory, the check
  `run_propose` makes for its own `--build`: once the dossiers parse and before any write, they print
  `dossier-move: refused · --build <slug> names no build folder <that path> · nothing written`.
  Observed by AC2.
- **S3** — gov's own call. No gov slug or unit id is a value in the shipped module. The one `apply`
  `TOOL-dLinkedLibrary-19` §4 Migration still owes, after the ask TOOL-dLinkedLibrary-27 lands, is
  spelled there `apply --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19`, the call S1 builds; its
  proposal-record glob, keyed by that unit, finds the records it files, so a later re-run skips them.
  Observed by AC3.
- **S4** — The README and the gate's remedy. In `tools/codebase-map/README.md`, section `## Contents`,
  the `dossier_move.py` bullet names `plan` and `apply` with both flags, and its sentence making
  `apply` the adopter's upgrade step (unit 19 S7) spells `apply --build <your build> --unit <your
  unit>`. The remedy `test_dossier_holds_no_prose` prints, in `tools/codebase-map/test_codebase_map.py`
  and its template `tools/codebase-map/test_codebase_map.template.py` alike, spells the same call, so
  the red gate an adopter meets names a call that runs. Observed by AC4.
- **S5** — The fixture. `tools/codebase-map/dossier_move.py#write_fixture` makes the build folder of
  the slug it is given, never a constant. The six cases of `tools/codebase-map/dossier_move.py#PLANTS`
  (PINNED at `2412059c1`) run `apply` under the fixture build `tFixture` and unit `TOOL-tFixture-1`,
  and `tools/codebase-map/dossier_move.py#check_plant` expects its record path and `**Serves:**` line to
  name them. `PLANTS` gains two cases:
  - `missing-argument` calls `main` for `apply` and for `plan`, each once without `--build` and once
    without `--unit`, and asserts exit 2 and the missing flag in what it printed;
  - `other-slug` makes the fixture with the build folder `tOther`. It first runs `apply --build tMissing
    --unit TOOL-tOther-1`, asserting exit 2, the refusal naming `memory/builds/tMissing`, no such folder
    made, and `tools/codebase-map/dossier_move.py#read_snapshot` unchanged. It then runs `apply --build
    tOther --unit TOOL-tOther-1`, asserting the moved record
    `memory/builds/tOther/build/<today>-build-TOOL-tOther-1-dossier-alpha.md` with `**Serves:** research
    TOOL-tOther-1`, every stub call carrying `--build tOther` and `--unit TOOL-tOther-1`, and every
    proposal record under `memory/builds/tOther/build/`.
  The stub `tools/codebase-map/dossier_move.py#STUB` already files under the `--build` and `--unit` it
  is passed, so it is unchanged. `tools/codebase-map/selftest.py#test_dossier_move_fixture` asserts
  every name in `PLANTS` passed, so both cases join it with no edit there. Observed by AC1 and AC2.
- **S6** — The version. `tools/codebase-map/map_lib.py#KIT_CODEBASE_MAP_VERSION` moves, since S1 to S5
  move the kit's shipped bytes. NOT OBSERVED by a criterion: the `kit epoch (shipped bytes move, the
  version moves)` leg grades it at the close.

## 3. Non-goals (OUT)

- The proposal call's `--feature` and `--name` spelling: `TOOL-dLinkedLibrary-38`'s (id 1).
- `apply`'s write order and re-run after a partial failure: id 66's item in `TOOL-dLinkedLibrary-52`.
  A re-run under a different `--unit` reads no proposal record of its own and proposes each seam again;
  that re-run is the same item's.
- Validating the slug's and the unit's shape before any path join, a `..` slug included:
  `TOOL-dLinkedLibrary-64` S14 (id 34 of the spec audit of units 37 to 53). S2 refuses only an absent
  build folder.
- A memory-root key in `.codebase-map.conf`: §8 F2.
- A grep arm refusing gov's own slugs in shipped kit files, the report's left-shift: a check over every
  kit, outside this clause.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-19` — `dossier_move.py`'s `plan` and `apply`, its record path, its `propose` call and the later `apply` its §4 Migration owes, which S1 to S3 parameterise (id 65)
- **hands-off** `TOOL-dLinkedLibrary-52` — `--build` and `--unit`, under which unit 52's re-run of `apply` writes (id 66)
- **hands-off** `TOOL-dLinkedLibrary-64` — `apply`'s `--build` and `--unit`, which unit 64 validates (id 34 of the spec audit of units 37 to 53)

## 4. Design

### Evidence

Read at `2412059c1`; no file under `tools/` moved between it and this revision's tip.

- `tools/codebase-map/dossier_move.py#BUILD` holds `dLinkedLibrary` and
  `tools/codebase-map/dossier_move.py#UNIT` holds `TOOL-dLinkedLibrary-19`. `derive_paths` joins the
  memory root, `builds`, `BUILD` and `build`, and names the record with `UNIT`; `derive_move` writes
  `**Serves:** research` and `UNIT`; `read_seams` globs `*-build-<UNIT>-reuse-proposal-<feature>-<n>.md`;
  `run_propose_call` passes `--build BUILD --unit UNIT`. These are the only readers of either constant
  beside the fixture's `write_fixture` and `check_plant`. A tracked-tree grep for `dossier_move.BUILD` or
  `dossier_move.UNIT` finds no reader outside the module.
- `tools/codebase-map/dossier_move.py#main` admits the argv `plan` or `apply` and nothing after it, and
  otherwise prints the docstring's usage paragraph and exits 2.
- `tools/codebase-map/dossier_move.py#run_apply` makes each moved record's parent folder with
  `parents=True` before any `propose`, so in an adopter it creates the folder of a build that does not
  exist there.
- `tools/memory-tree/reuse_entries.py#run_propose` refuses `--build <slug> names no build folder`, exit
  2, when `<MEMORY_ROOT>/builds/<slug>` is not a directory, and writes its record
  `<MEMORY_ROOT>/builds/<slug>/build/<date>-build-<unit>-reuse-proposal-<tail>.md`.
  `tools/memory-tree/reuse_entries.py#build_parser` declares `--build` and `--unit` `required=True`.
- `tools/memory-tree/research_returns.py#read_conf` reads `.memory-tree.conf`, `MEMORY_ROOT` defaulted
  to `memory`. `tools/codebase-map/map_lib.py#load_conf` reads `.codebase-map.conf`, which holds
  `MAP_ROOT` and no memory root; `tools/codebase-map/map_lib.py#map_root` joins it.
- `tools/codebase-map/test_codebase_map.py#test_dossier_holds_no_prose` and its template's copy print
  the remedy `python <kit>/dossier_move.py apply` bare, which S1 makes exit 2.
- `tools/codebase-map/dossier_move.py#STUB` writes its proposal record under `memory/builds/<--build>/build/`,
  named by `--unit`.
- `TOOL-dLinkedLibrary-19` §9 rev-8 names, for this unit, no hand-off change: the record path and the
  `propose` call S1 to S3 parameterise are the ones the module above spells. Its §4 Migration spells
  the later call `apply --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19`.
- `python tools/codebase-map/dossier_move.py plan` in gov at `2412059c1` printed `0 part(s) to move`
  and one `to propose` line per seam, every dossier already moved by unit 19's pass.

### Files touched (estimate)

- `tools/codebase-map/dossier_move.py`: S1, S2, S3, S5
- `tools/codebase-map/README.md`: S4
- `tools/codebase-map/test_codebase_map.py` and `tools/codebase-map/test_codebase_map.template.py`: S4's remedy
- `tools/codebase-map/map_lib.py`: S6, `KIT_CODEBASE_MAP_VERSION`

### Alternatives rejected

- **Defaults derived from the run's own build.** `apply` runs in an adopter's update, often with no
  run-state to derive from; a required argument fails loudly where a guessed default writes into the
  wrong folder.
- **`plan` without the flags.** It would print a destination path naming no build, and could not tell
  which seams are filed, since a proposal record is named by its unit.

## 5. Production-readiness checklist

- security — the slug must name an existing build folder before any write; nothing is written outside
  it and the map. Shape validation is `TOOL-dLinkedLibrary-64`'s.
- perf / scale — unchanged.
- error / empty / loading states — a missing flag, or an absent build folder, exits 2 naming it before
  any write.
- observability — every `wrote` line's path names the build folder and the unit; the refusal names
  the folder it looked for.
- risks — none beyond `TOOL-dLinkedLibrary-19`'s.
- testing — the fixture's `missing-argument` and `other-slug` cases, S5.
- migration — the adopter's own `apply` call, S4; gov's owed call keeps unit 19's spelling, S3.
- user docs — the codebase-map README, S4; a grep of `help/` for `dossier_move` finds no page.

## 6. Acceptance criteria

- **AC1** — When `python tools/codebase-map/dossier_move.py --fixture --plant missing-argument` runs, it
  prints `fixture missing-argument · PASS`; and `python tools/codebase-map/dossier_move.py apply --unit
  TOOL-x-1` run in gov exits 2 with `--build` on its stderr.
  Red when: `apply` or `plan` falls back to a built-in build or unit, or parses past a missing flag.
- **AC2** — When `python tools/codebase-map/dossier_move.py --fixture --plant other-slug` runs, it prints
  `fixture other-slug · PASS`: under `tMissing` it exited 2 naming the folder and wrote nothing, and
  under `tOther` every moved record and proposal record landed under `memory/builds/tOther/build/`
  naming `TOOL-tOther-1`.
  Red when: a record lands under another build, an absent build folder is created, or a write precedes
  the refusal.
- **AC3** — When `grep -nE '"dLinkedLibrary"|"TOOL-dLinkedLibrary-[0-9]+"|^(BUILD|UNIT) = '
  tools/codebase-map/dossier_move.py` runs at this pass's tip, it prints nothing; and `python
  tools/codebase-map/dossier_move.py plan --build dLinkedLibrary --unit TOOL-dLinkedLibrary-19` run in
  gov exits 0 and prints `0 part(s) to move`.
  Red when: the shipped module spells gov's build or unit as a value, or the call unit 19's §4
  Migration owes does not parse.
  figure: the seam count on the same summary line is DERIVED at observation.
- **AC4** — When `git grep -n "dossier_move.py apply --build <your build> --unit <your unit>" --
  tools/codebase-map/README.md tools/codebase-map/test_codebase_map.py
  tools/codebase-map/test_codebase_map.template.py` runs, it prints the `## Contents` bullet's upgrade
  sentence and the remedy line of each test file.
  Red when: the README's step or the gate's remedy omits the arguments.

## 7. Gates

`codebase-map kit selftest` · `codebase-map gate coverage` · `codebase-map adopter e2e` · `policy fixtures` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/codebase-map/selftest.py · covers AC1 AC2 · the `missing-argument` and `other-slug` plants joining `test_dossier_move_fixture` through `PLANTS`, the failing case staged by a default build in `run_apply` · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 19 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Where does `apply` read the memory root its records land under in an adopter?** Options:
  (a) the memory-tree kit's `.memory-tree.conf` `MEMORY_ROOT`, through
  `tools/memory-tree/research_returns.py#read_conf`, as `tools/codebase-map/dossier_move.py#derive_paths`
  already reads it and as `tools/memory-tree/reuse_entries.py#run_propose` reads it for the proposal
  record; (b) a new `MEMORY_ROOT` key in `.codebase-map.conf`, read by
  `tools/codebase-map/map_lib.py#load_conf` beside `MAP_ROOT`, as the brief's R2 suggested. (b) gives one
  fact a second owner, so a moved record and the proposal record filed beside it could land under
  different roots; (a) keeps the memory-tree kit its owner and changes no code.
  RESOLVED (agent, 2026-12-06, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 25 unit specs, id 65
  (HIGH, item R14).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-64, promoted from the spec audit of units 37 to 53; nothing else moved.
- rev-3 · 2026-12-06 · §1 · §2 S1 to S6 · §3 · §4 · §5 · §6 AC1, AC2, AC3, AC4 · §7 · §8 F2 added,
  resolved · §10 · by the brief 2026-12-06-prompt-TOOL-dLinkedLibrary-50-alignment-brief, against
  `2412059c1`. R1: S1 to S3 and S5 re-stated against `tools/codebase-map/dossier_move.py` as unit 19
  built it, by symbol: the constants `BUILD` and `UNIT` and their four readers, `main`'s argv, and the
  fixture's `write_fixture`, `check_plant` and `PLANTS` gaining `missing-argument` and `other-slug`.
  R2: S2 names the memory root's reader, `research_returns.py#read_conf` over `.memory-tree.conf`, not
  the codebase-map conf the brief suggested (§8 F2). R3: unit 19 rev-8 changes nothing this unit
  parameterises, confirmed against the module; S3 keeps the call its §4 Migration owes. R4: S4 points at
  the README's `## Contents` bullet by section. R5: rev-2's "`plan` takes neither" no longer holds, since
  `plan` prints record paths naming both and reads the unit's proposal records; S1 makes both flags
  required on `plan` too. R6: rev-2's AC3 grep would print the docstring's provenance cite of unit 19;
  AC3 now greps string values and the constants. R7: rev-2 left the kit version unmoved; S6 moves it, and
  §7 names `policy fixtures` and the kit epoch leg its file trips. R8: `apply` creates the absent build's
  folder before `propose` refuses (§1, §4 Evidence). R9: the gate's remedy in both test files spells the
  bare `apply` S1 refuses; S4 rewrites it, with S1's **Readers:** clause.

## 10. Reuse audit

The seam extended is `TOOL-dLinkedLibrary-19`'s `tools/codebase-map/dossier_move.py#main` and the four
functions that spell its constants, whose `propose` call goes through
`tools/memory-tree/reuse_entries.py#run_propose`, already parameterised by `--build` and `--unit`. S1
takes the parser shape of `tools/memory-tree/reuse_entries.py#build_parser`, and S2 the build-folder
check of `run_propose`, rather than adding a resolver. `reuse_lookup.py` ranked `SlugPattern` and
`derive_slug_grammar` in `tools/memory-tree/id_grammar.py`, which validate a slug's shape, unit 64's
part, and `resolve_kit_dir` and `kit_rel`, which locate kits, not builds; no existing seam fits beyond
the arguments `propose` already takes.

Recall terms used: `python tools/codebase-map/reuse_lookup.py "require a build slug and unit id argument and refuse when the build folder is absent"` · `python tools/codebase-map/reuse_lookup.py "find which kit directory an installed file lives in"` · `python tools/memory-recall/query.py "how is a promoted spec-audit finding repaired by a unit placed after the unit it repairs" --terms "spec-audit promoted finding repairs order rescope add batch minors disjoint write set"`
