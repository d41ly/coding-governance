# TOOL-dLinkedLibrary-88 — the CI census refuses a flow-style Azure `variables:` value or item as an unreadable item form

**Status:** CLOSED · rev-3 · 2026-12-14 · node d · Tier-2 · base 5fede642 · streams tooling · order 33 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-88-deviation-881.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-88-deviation-881.md) | deviation | — |
| [2026-12-14-build-TOOL-dLinkedLibrary-88-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-88-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-88-1-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-88-1-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-88-2-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-88-2-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-88-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-88-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-88-rev3-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-88-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-87-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 81 to 86
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-81-spec-audit.md`) confirmed
finding **id 27 at HIGH**, report item **H2**. No other id shares the item.

At rev-2 a flow value of an Azure `variables:` key graded `importable`: `variables: [ { group:
release-vars } ]`, `variables: { CONFIG: Release }`, or a list item `- { group: x }`. `TOOL-dLinkedLibrary-81`,
CLOSED and merged at `67fde3810`, closed that hole by deny by default but not by name. Its build decided,
as a `Decided:` trailer on `7482c28d2`, that any non-empty value on a `variables:` key's line reads as a
scalar, `<form>` `expression`, until this unit's flow test lands ahead of it; and its first-key branch
reads a flow item's text up to its first colon as `<form>`. So at the run head `e94e7af5a` a flow value
refuses as `expression`, a flow item as a fragment such as `{ group`, and an empty `variables: {}` or
`variables: []`, which declares no variable, refuses as `expression`: a false refusal 81 §5 rules out.

This unit puts the flow tests in front of 81 S2's scalar and first-key branches. Any non-empty flow value
of `variables:`, and any list item opening a flow collection, refuses the jobs its block applies to as
`unreadable variables item flow`, and an empty flow collection refuses nothing. It repairs
`TOOL-dLinkedLibrary-81` and builds one step after it (order 33).

**Rows left to build at rev-3.** Rev-3 re-read every row at the run head `e94e7af5a` (§2's table, §4
Evidence). S1, S2, S3, S4 and S5 all stay to build; the built tree holds none of them. The refusal S1 to
S3 ask for is held by 81's built branches, but under the reasons `expression` and a first-key fragment,
not `flow`; S4 is red at the head; and no case of S5 exists. AC1 to AC5 all stay, each red at the head.
The unit does not retire.

## 2. Scope (IN)

Each row of rev-2, re-read at `e94e7af5a` by this revision's probe (§4 Evidence):

| Row | At `e94e7af5a` | Evidence |
|---|---|---|
| S1 | stays, as a reason | `variables: [ { group: release-vars } ]` and `variables: { CONFIG: Release }` each refuse both plain jobs as `unreadable variables item expression`, by 81 S2's scalar branch, the first test of `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_ci_credential`. No job reads `flow`. |
| S2 | stays, as a reason | A stage-level `- { group: stage-vars }` item refuses its stage's jobs as `unreadable variables item { group`, the first-key branch's text up to the colon, and the other stage's jobs give no reason; a `- [ a, b ]` item reads `unreadable variables item [ a, b ]`. |
| S3 | stays | The precedence holds by the patterns alone: 79 S2's `- group:` read opens a dash and then a key, as the `- template:` reading does, so neither matches `- {`. The reason does not: `- { template: vars.yml }` refuses as `unreadable variables item { template`. |
| S4 | stays, red | `variables: {}` and `variables: []` each refuse both plain jobs as `unreadable variables item expression`. |
| S5 | stays | `git grep -n -e 'variables: \[' -e 'variables: {' e94e7af5a -- tools help` prints nothing: no case of the `ci-census` plant holds a flow tree. |

- **S1** — The flow value. In `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested
  `read_ci_credential`, an `azure-pipelines.yml` `variables:` key, at any level 81 S1 reads, whose value
  on the key's line, its trailing comment stripped as 81 S2 strips one, opens `[` or `{` after optional
  whitespace refuses every job its block applies to, in 81 S2's slot and scope. Each job reads
  `refused: unreadable variables item flow`. The test runs after S4's and before 81 S2's scalar branch,
  which then reads only a value opening neither `[` nor `{`. Observed by AC1, AC2 and AC4.
- **S2** — The flow item. A list item of a `variables:` block whose text after the dash opens `{` or `[`
  refuses the same jobs with the same reason, `<form>` `flow`, read before 81 S2's first-key branch, so
  no fragment of a flow collection names a form. Observed by AC3.
- **S3** — Precedence. The flow tests run before any item reading, so 79 S2's `- group:` reading and the
  `- template:` reading, whichever reason `TOOL-dLinkedLibrary-82` S1 lands for it, read block items only
  and never see a flow item; a flow-style group or template reads `refused: unreadable variables item
  flow`. Observed by AC1 and AC3.
- **S4** — The empty collection. A `variables:` whose whole value on the key's line, its comment
  stripped, is `[]` or `{}` declares no variable and refuses nothing, as 81 §5 states for an empty block.
  The test runs first, before S1's and before 81 S2's scalar branch. Observed by AC5.
- **S5** — The plants, cases joining `tools/memory-tree/adopt_program.py#FX_CI_APPLIED_BLOCKS`, read by
  `adopt_program.py --fixture --plant ci-census`, each a whole-file scratch tree of its own at
  `azure-pipelines.yml`: a tree whose pipeline-level line is `variables: [ { group: release-vars } ]`
  over `FX_CI_AZURE_PLAIN_JOBS`, `publish` running `./publish.sh` and `test` running `npm test`; one whose
  pipeline-level line is `variables: { CONFIG: Release }` over the same jobs; one with stages `a` and
  `b`, stage `a` holding a stage-level `variables:` list whose only item is `- { group: stage-vars }` and
  stage `b` none, each stage holding the two jobs named per stage as the case `TOOL-dLinkedLibrary-81 AC2`
  names them; and one whose pipeline-level line is `variables: {}` over the plain jobs. Observed by AC1
  to AC5.

## 3. Non-goals (OUT)

- Reading a flow collection's items: the census stays a text reader, as 63 §3 keeps it, and the closed
  set refuses what it does not read.
- Re-spelling 81 S2's scalar or first-key branch for a value or item that is not flow: each keeps its
  `expression` or first-key reason.
- GitLab's and GitHub's variable blocks: 79 S1's rows for them, and 83 S1's flow reading of `default:`,
  are unchanged.
- The page sentence naming the item forms the census reads: the minors batch `TOOL-dLinkedLibrary-91`,
  its item for ids 7 and 25, which names flow style beside them.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-81` — S1's closed set, S2's `unreadable variables item <form>` reason, its scalar and first-key branches and its scoping, which S1 to S4 run ahead of and extend to a flow value and a flow item (id 27)
- **hands-off** `TOOL-dLinkedLibrary-91` — the `flow` form S1 and S2 add, which unit 91's page sentence names among the refused item forms (ids 7, 25)
- **hands-off** `TOOL-dLinkedLibrary-94` — S1's flow test and S4's empty-collection test, which unit 94 applies to a value on the line after the key (id 22)
- **hands-off** `TOOL-dLinkedLibrary-96` — S1, S3 and S4 with AC4, whose order before 81 S2's scalar branch unit 96's S1 and S2 state and restage at this unit's pass, and this unit's pass, which lands 91 S3's page sentence and the map re-render, by S3 and S12 (ids 1, 25, 2, 11)

## 4. Design

### Evidence

- 81 is built: `tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_ci_credential` first
  returns `unreadable variables item expression` for any non-empty text after the key's colon, its
  comment stripped, then reads each item at the block's first child indent: `- name:`, `- group:` or a
  plain key, and otherwise `<form>` `expression` for `${{` or the item's text up to its first colon. No
  branch tests `[` or `{`.
- The same function reads the pipeline-level block, each stage's own and a job's own, the last through
  `read_block_credential` with `names=False`, so one test there covers every level 81 S1 reads.
- `7482c28d2`'s first `Decided:` trailer reads a non-empty value on the key's line as `expression`,
  deny by default until this unit's flow test lands ahead of it.
- 81 §5 (`memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-81.md`, §5) states that
  an empty `variables:` block refuses nothing.
- 83 S1 (`memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-83.md`, S1) reads a flow
  collection for GitLab's `default:` only.
- 82 is INPROGRESS at this revision, and its S1
  (`memory/builds/dLinkedLibrary/spec/2026-10-27-spec-TOOL-dLinkedLibrary-82.md`, S1) replaces the interim
  `- template:` reason with `unreadable credentials template <path>`; S3 holds whichever reason it lands,
  since both read block items only.
- Azure YAML is YAML 1.2, so a flow sequence or flow mapping is a legal `variables:` value.

**The probe at `e94e7af5a`.** A scratch script imported `adopt_program` from
`tools/memory-tree/` by `python -I` and printed `read_ci_jobs` over each tree, its jobs the plain jobs of
`FX_CI_AZURE_PLAIN_JOBS` or, for the stage tree, the per-stage jobs of the case `TOOL-dLinkedLibrary-81
AC2`:

| Tree | Each job's reason at `e94e7af5a` | After this unit |
|---|---|---|
| `variables: [ { group: release-vars } ]` | `unreadable variables item expression` | `... flow` |
| `variables: { CONFIG: Release }` | `unreadable variables item expression` | `... flow` |
| stage `a`'s `- { group: stage-vars }` | stage `a`: `unreadable variables item { group`; stage `b`: none | stage `a`: `... flow`; stage `b`: none |
| `- [ a, b ]` item | `unreadable variables item [ a, b ]` | `... flow` |
| `- { template: vars.yml }` item | `unreadable variables item { template` | `... flow` |
| `variables: {}` | `unreadable variables item expression` | none, `importable` |
| `variables: []` | `unreadable variables item expression` | none, `importable` |

### Mirrors at rev-3

- `TOOL-dLinkedLibrary-91`, DEFERRED: its page sentence names flow style among the refused forms, and
  S1 and S2 keep the `flow` form. The edge reads true.
- `TOOL-dLinkedLibrary-94`, DEFERRED: it applies S1's flow test and S4's empty test to a value on the
  next line. Both stay. The edge reads true.
- `TOOL-dLinkedLibrary-96`, DEFERRED: its S1's order, the flow and empty tests before 81 S2's scalar
  branch, is now this unit's own S1 and S4, since 81 built that branch first, and its ledger amendment
  line still restates it. Its S2 and AC2 moved: they say AC4's staged copy reads AC1's tree `importable`,
  but at rev-3 that copy reads `unreadable variables item expression`, which AC4 now expects. The edge
  still reads true of what this unit keeps; unit 96's own text is its correction to make.

### An Azure file after S1, S3 and S4

```yaml
variables: [ { group: release-vars } ]   # S1: refused, item form flow; `variables: {}` would refuse nothing
jobs:
- job: publish
  steps:
  - script: ./publish.sh       # refused: unreadable variables item flow
```

### Rollout

Order 33 beside `TOOL-dLinkedLibrary-87`. Both write `adopt_program.py`, so the build method's M6 clause 1
(`doc.build-method`) sequences the passes; neither reads the other's plant. `TOOL-dLinkedLibrary-82`, at
order 32, writes the same function and lands before this pass.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S5

### Alternatives rejected

- **Reading flow items as 83 S1 does, then applying 81 S1's item test.** It needs key extraction inside
  a flow collection, which 83's token search does not give: a parser in all but name, for a style Azure
  pipelines rarely use. Refusing is deny by default and costs a false refusal at most.
- **Refusing `[]` and `{}` too, as the head does.** They declare nothing, and 81 §5 reads an empty
  block as refusing nothing.
- **Retiring S1 and S2 as held by 81's refusal.** F2 weighs it.

## 5. Production-readiness checklist

- security — names the refusal 81 already gives a job whose variables, a group or template included,
  arrive in flow style; deny by default stays, and only an empty collection is let through.
- perf / scale — one prefix test per `variables:` value and item.
- error / empty / loading states — S4: an empty flow collection refuses nothing; an unclosed one still
  opens `[` or `{` and refuses.
- observability — each refusal names the form `flow`, not `expression` or a fragment of the collection.
- risks — a pipeline writing harmless variables in flow style refuses its jobs, as it does at the head;
  the owner may rule a job in.
- testing — S5's cases under `adopt_program.py --fixture`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — the page sentence is unit 91's item for ids 7 and 25.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs `adopt
  census`, both jobs of the tree whose line is `variables: [ { group: release-vars } ]` read `refused:
  unreadable variables item flow`.
  Red when: 81 S2's scalar branch reads the flow value first, and the jobs read `refused: unreadable
  variables item expression`, as they do at `e94e7af5a`.
- **AC2** — When the same plant runs, both jobs of the tree whose line is `variables: { CONFIG: Release }`
  read `refused: unreadable variables item flow`.
  Red when: a flow mapping value reaches the scalar branch and reads `expression`, as at `e94e7af5a`.
- **AC3** — When the same plant runs, both jobs of stage `a`, whose list holds `- { group: stage-vars }`,
  read `refused: unreadable variables item flow`, and both jobs of stage `b` read `importable`.
  Red when: the first-key branch names the form `{ group`, as at `e94e7af5a`, or a stage-level hit
  reaches another stage.
- **AC4** — When a scratch copy of `adopt_program.py` without S1's flow-value test runs the same plant by
  `python -I`, both jobs of AC1's tree print `refused: unreadable variables item expression`.
  Red when: the staged break leaves the jobs reading `flow`, so the plant does not discriminate S1.
- **AC5** — When the same plant runs, both jobs of the tree whose line is `variables: {}` read
  `importable`.
  Red when: an empty flow collection refuses its jobs, as the scalar branch refuses them `expression` at
  `e94e7af5a`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 AC5 · the `ci-census` plant's flow-style `variables:` trees, the failing case staged by 81 S2's scalar and first-key branches reading ahead of the flow tests · none

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — Do S1 and S2 stay to build, now 81 refuses a flow value and a flow item?** Rev-3 found the
  refusal held at `e94e7af5a` and the reason not. Options: (a) keep S1 to S5: the flow tests name the
  form `flow`, run ahead of the scalar branch, and give S4 the place it needs; (b) keep only S4 and its
  `variables: {}` case, and leave a flow value reading `expression` and a flow item a fragment such as
  `{ group`. (b) leaves unit 91's page sentence naming a `flow` form no job reads and unit 94 applying a
  flow test that does not exist, and keeps a reason that quotes a piece of the collection rather than
  naming a form. RESOLVED (agent, 2026-12-14, delegated): (a), rung 3, the precedent 81 rev-5 set in
  keeping a row whose behaviour was half held. options: (a) > (b) · pick: (a) · admitted-by:
  principle.p18 · widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 81 to 86, id 27 (HIGH, item
  H2).
- rev-2 · 2026-10-27 · §3 · the hands-off edges to units 94 and 96, the mirrors of the
  consumes-from edges their specs declare, promoted from the spec audit of units 87 to 91;
  no scope or criterion moved.
- rev-3 · 2026-12-14 · §1, §2 S1 to S5 and its row table, §3's second non-goal and the 81 edge, §4, §5,
  §6 AC1 to AC5, §7's arm, §8 F2 added and resolved, §10 · re-aligned at `e94e7af5a` by the brief
  2026-12-14-prompt-TOOL-dLinkedLibrary-88-rev3-brief. R1: unit 81 is CLOSED, merged at `67fde3810`; its
  scalar branch reads every flow value, `{}` and `[]` included, as `expression`, and its first-key branch
  reads a flow item as a fragment. So S1 to S3 stay as reasons, ordered ahead of those branches, S4 stays
  red, S5 stays, and every `Red when:` now names the head's reading, not `importable`. R2: unit 82 is
  INPROGRESS; S3 is a statement about block items and holds whichever template reason 82 lands. R3: the
  edges to 91 and 94 read true; unit 96's S2 and AC2 moved, since AC4's staged copy now reads
  `expression`. Rows left to build: S1 to S5; the unit does not retire.

## 10. Reuse audit

The seam extended is 81 S1 and S2's closed-set item read, built as
`tools/memory-tree/adopt_program.py#read_ci_jobs`'s nested `read_ci_credential` inside
`TOOL-dLinkedLibrary-8`'s `ci-job` class, with 79 S3's scoping reused for the refusal; S1 and S4 sit in
front of its scalar branch and S2 in front of its first-key branch. `python
tools/codebase-map/reuse_lookup.py "read a yaml flow collection value in a ci file"` ranked `read`,
`read_text`, `read_conf` and `read_journal`, none a CI or YAML reader, so no existing seam fits beyond the
census being extended; 83 S1's flow reading was weighed and rejected in §4.

Recall terms used: `python tools/memory-recall/query.py "how does the census read a yaml flow sequence or flow mapping value" --terms "census ci-job flow mapping sequence bracket azure variables group refused closed-set reader"`
