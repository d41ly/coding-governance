# TOOL-dLinkedLibrary-76 — the CI census refuses a GitLab indirection key under `default:`, which reaches every job

**Status:** CLOSED · rev-3 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 24 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-76-deviation-761.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-76-deviation-761.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-76-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-76-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-76-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-76-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-76-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-76-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-76-alignment-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-76-alignment-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-76-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-76-build-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 65 to 74
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md`) confirmed
finding **id 32 at HIGH**, report item **H2**. No other id shares the item.

`TOOL-dLinkedLibrary-71` S1 refuses an `extends:` or `<<:` key, a `!reference` tag or an alias `*<name>`
in the lines its per-job test reads: a GitLab job's own block and the lines of `default:`'s
`before_script`, `script` and `after_script` children that `TOOL-dLinkedLibrary-63` S1 joins to every job
(`tools/memory-tree/adopt_program.py#GITLAB_DEFAULT_KEYS`). `default:` is not a job, and its other
children join no job. So a `default:` holding `<<: *publish`, with `npm publish` behind the anchor
`&publish` of a hidden job, injects a publish into every job, and each plain job grades `importable`. That bypasses the deny-by-default rule 63's F2 settled.

This unit runs 71's indirection test over every line below `default:`, refuses every job of the file
through 71's one file-wide function when it hits, and plants the inherited cases. It repairs
`TOOL-dLinkedLibrary-71` and builds one step after it (order 24).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each re-read at the run branch's head `ec09996f4`.
Landed by `TOOL-dLinkedLibrary-8` (CLOSED): the census reader
`tools/memory-tree/adopt_program.py#read_ci_jobs`, its GitLab job heads (a top-level key matching
`^([\w][\w .-]*):\s*$` outside `tools/memory-tree/adopt_program.py#GITLAB_KEYS`, which holds `default`,
so `default:` and a `.hidden` key are never heads) and its nested `read_block`, which lowercases a line
and every following line until the first one that is non-blank, no comment and indented no deeper; the
class scan `tools/memory-tree/adopt_program.py#scan_practices`, which renders a reason as the `State`
`refused: <reason>`; the fixture `tools/memory-tree/adopt_program.py#run_fixture`, whose nested `check`
prints `held` or `MISSED` per case, and the self-test `tools/memory-tree/adopt_program.py#run_selftest`.
Landed by `TOOL-dLinkedLibrary-51` (CLOSED at `3998d5c99`): the line fold
`tools/memory-tree/adopt_program.py#derive_ci_line`, the table
`tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, and the `ci-census` plant,
`tools/memory-tree/adopt_program.py#PLANTS`, `tools/memory-tree/adopt_program.py#FX_CI_TREE`,
`tools/memory-tree/adopt_program.py#FX_CI_STATES` and
`tools/memory-tree/adopt_program.py#check_ci_census_plant`. Landed by `TOOL-dLinkedLibrary-63` (merged at
`ebc27b934`, CLOSED at `014f91342`): `tools/memory-tree/adopt_program.py#GITLAB_DEFAULT_KEYS`; the
`default:` block of `read_ci_jobs`'s GitLab branch, found as the line `^default:\s*$`, its child lines
`kids`, their least indent `least`, and `joined`, the lines of each `GITLAB_DEFAULT_KEYS` child at that
indent, appended to every GitLab job's block; `tools/memory-tree/adopt_program.py#CI_OPAQUE_KEYS`, its
`gitlab` entry `("trigger", "include")`; the nested `read_job_refusal` of `read_ci_jobs`, which for a
GitLab or Azure job returns the `CI_REFUSE_PATTERNS` hit, else the first folded line, the head excepted,
keyed by a `CI_OPAQUE_KEYS` key, as `opaque step <key> <value>`, else the credential rule; the
in-process text `tools/memory-tree/adopt_program.py#FX_CI_DEFAULT`, which `check_ci_census_plant` grades
by a direct `read_ci_jobs` call; the census paragraph of the module docstring of
`tools/memory-tree/adopt_program.py`; and the `ci-job` row of `help/adopt.md` section "1. `adopt
census`". Landed by `TOOL-dLinkedLibrary-47` (`f2cffe946`): the `adopt program selftest` leg of
`tools/gate-legs.json`, which runs `adopt_program.py --selftest` and so every plant.

Built before this unit, and not at the head: `TOOL-dLinkedLibrary-71` (DEFERRED, rev-5, order 23), its S1
per-job test of a GitLab job's folded lines, which names the first line keyed by a
`CI_OPAQUE_KEYS["gitlab"]` key, `extends` and `<<` added, or whose value opens with `!reference` or is an
alias `*<name>`; its S2 file-wide function `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`,
called for a top-level `include:` ahead of any per-job rule; and its S5 clause of the `ci-job` row.
`TOOL-dLinkedLibrary-72` and `TOOL-dLinkedLibrary-73` (DEFERRED, rev-3, order 23) build after 71 over
the same file and mint nothing this unit reads. If the pass base holds no `derive_ci_file_refusal`, 71
has not landed and this pass stops.

Divergences, each restated below. An in-process probe of `read_ci_jobs` at `ec09996f4` over the three
texts of S4 gave each `test` job no reason (DERIVED by that probe). 71 S1 already covers part of rev-2's
S1: a `!reference` or alias in a `GITLAB_DEFAULT_KEYS` child of `default:` reaches every job through
63's `joined` lines, so at 71's tip the S4 `!reference` text's `test` reads 71's per-job reason
`opaque step !reference [.publish, script]`, not `importable`; this unit consumes 71's test rather than
stating a second, and AC1 is red at 71's tip by its reason alone. A `<<:` or any other child of
`default:` outside `GITLAB_DEFAULT_KEYS` joins no job, so 71 leaves it unread and AC2 is red at 71's tip.
S3's readable set is built: a `default:` with no indirection and `default:` read as no job, both by
units 8 and 63, so AC3 is a staged regression check. The plant writes one scratch tree, `FX_CI_TREE`,
whose `.gitlab-ci.yml` holds 63's `default:`, and a `default:` hit there would refuse every GitLab job
units 63 and 71 grade, so rev-2's separate scratch trees are in-process texts, as 63 graded
`FX_CI_DEFAULT`.

- **S1** — The test over `default:`, one test. 71 S1's per-line test is lifted, unchanged, out of the
  nested `read_job_refusal` into a nested function of `tools/memory-tree/adopt_program.py#read_ci_jobs`,
  `read_opaque_step(block)`, which returns the key and value 71 S1 names for the first hit of `block`, or
  None; `read_job_refusal` calls it where its inline scan stood, so every job reason 71 gives is
  unchanged. In the GitLab branch, `read_opaque_step` also runs over every line of `default:`'s block,
  its `default:` line excepted, at any depth below it, each line folded by `derive_ci_line` as a job's
  are. Observed by AC1 and AC2.
- **S2** — A `default:` hit, file-wide. A hit refuses every job of the file:
  `read_ci_jobs` returns `derive_ci_file_refusal` over its job heads with the reason
  `opaque step <key> default:<child>`, `<key>` as 71 S1 names it (`!reference`, `alias`, `<<` or a
  `CI_OPAQUE_KEYS["gitlab"]` key) and `<child>` the key of the nearest line at or above the hit, among
  `default:`'s lines, at 63's `least` indent, so a hit on that line itself names its own key and
  `<<: *publish` directly under `default:` reads `opaque step << default:<<`. The test runs after 71
  S2's top-level `include:` test, whose reason stands where both hit, and before any per-job rule. A
  `default:` is not a job and has no census row. This unit mints no second file-wide function and adds
  no key to `CI_OPAQUE_KEYS`. Observed by AC1 and AC2.
- **S3** — What stays readable. A `default:` none of whose lines `read_opaque_step` hits, its
  `GITLAB_DEFAULT_KEYS` lines joined as 63 S1 states, leaves a plain job graded as 63 S1 to S3 and 71 S3
  state; an anchor definition `&<name>` is no hit. Observed by AC3.
- **S4** — The cases, in-process texts of `adopt_program.py --fixture --plant ci-census`. A new
  constant `tools/memory-tree/adopt_program.py#FX_CI_GITLAB_DEFAULTS` maps three case names to a
  `(text, rows)` pair each, as `FX_CI_DEFAULT` pairs its text and rows, and `check_ci_census_plant`
  grades each by `read_ci_jobs(text, ".gitlab-ci.yml") == rows` under its case name:

  | Case name | Text | Rows |
  |---|---|---|
  | `TOOL-dLinkedLibrary-76 AC1` | `default:` holding `before_script: !reference [.publish, script]`, a hidden `.publish` whose `script:` list runs `npm publish`, and a job `test` whose `script:` list runs `npm test` | `test` at `opaque step !reference default:before_script` |
  | `TOOL-dLinkedLibrary-76 AC2` | a hidden `.publish: &publish` whose `script:` list runs `npm publish`, the anchor first as YAML requires, then `default:` holding `<<: *publish`, and the same `test` job | `test` at `opaque step << default:<<` |
  | `TOOL-dLinkedLibrary-76 AC3` | `default:` holding `before_script: &setup` over the list item `npm ci`, and the same `test` job | `test` at None |

  The comment above the constant and the docstring of `check_ci_census_plant` name this unit's cases;
  `FX_CI_TREE` and `FX_CI_STATES` are unchanged. Observed by AC1 to AC3.
- **S5** — The page and the docstrings. The `ci-job` row of `help/adopt.md` section "1. `adopt census`",
  after 71 S5's GitLab indirection clause, and the docstring of `read_ci_jobs` with the census paragraph
  of `tools/memory-tree/adopt_program.py`'s module docstring, carry the sentence "A `!reference`, alias or
  merge key under `default:` refuses every job in the file.", its words `under`, `default:`,
  `refuses every job` on one line. Observed by AC4.

## 3. Non-goals (OUT)

- Resolving `default:`, an anchor or a hidden job: the census stays a text reader, as 63's section 3 and
  71's section 3 keep it.
- The `default:` line's own value and flow style: `TOOL-dLinkedLibrary-83`.
- GitLab's other job-wide top-level blocks: `TOOL-dLinkedLibrary-84`.
- Credentials `default:` carries, such as `id_tokens:`: `TOOL-dLinkedLibrary-79`.
- The job-level keys and the top-level `include:`: `TOOL-dLinkedLibrary-71` S1 and S2, unchanged.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-71` — S1's indirection test, lifted into `read_opaque_step`, S2's file-wide function `tools/memory-tree/adopt_program.py#derive_ci_file_refusal`, S3's readable set and the `ci-census` plant, which S1 and S2 extend to `default:` (id 32)
- **hands-off** `TOOL-dLinkedLibrary-83` — S1's indirection test over `default:`, S2's file-wide refusal and S4's plant trees, which unit 83 extends to the `default:` line's own value and to flow style (id 32 of the spec audit of units 75 to 80)
- **hands-off** `TOOL-dLinkedLibrary-84` — S1's indirection test, S2's file-wide refusal and S3's application of `default:`'s script lines, which unit 84 runs over every other job-wide top-level block (id 33 of the spec audit of units 75 to 80)
- **hands-off** `TOOL-dLinkedLibrary-86` — S2's reason and file-wide refusal and S4's plant trees, which unit 86 completes (ids 8, 42, 19, 24, 37 of the spec audit of units 75 to 80)

## 4. Design

### Evidence

- `tools/memory-tree/adopt_program.py#read_ci_jobs`: the GitLab branch builds `joined` from the
  `default:` children at the `least` indent whose key is a `GITLAB_DEFAULT_KEYS` entry, so a child keyed
  `<<`, `image` or `cache` reaches no job's block; `read_job_refusal` scans `read_block(i) + joined`.
- `tools/memory-tree/adopt_program.py#GITLAB_KEYS` holds `default`, so `default:` is never a job head.
- The probe of section 2 at `ec09996f4`: each S4 text's `test` reads no reason (DERIVED by that probe).
- `git ls-files` lists no `.gitlab-ci.yml` at the head, so S4's texts are the whole population.

### A GitLab file after S1 and S2

```yaml
.publish: &publish
  script: [npm publish]     # hidden: no head, no row
default:
  <<: *publish              # S1: read_opaque_step hits, child `<<`
test:
  script: [npm test]        # S2: opaque step << default:<<
```

### Rollout

Order 24 beside `TOOL-dLinkedLibrary-77` and `TOOL-dLinkedLibrary-78`, after 71, 72 and 73 at order 23.
All write `tools/memory-tree/adopt_program.py`, so BUILD-METHOD M6's clause 1 sequences the passes. This
unit's own additions are `read_opaque_step`, the `default:` test and its call of 71's file-wide
function, `FX_CI_GITLAB_DEFAULTS`, its grading lines in `check_ci_census_plant`, and S5's sentence; none
is a constant, function, plant job, `FX_CI_STATES` key or help clause 71, 72 or 73 mints.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4, and S5's docstring lines
- `help/adopt.md`: S5

The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` does not move: S4 adds no
scratch adopter, no job to `FX_CI_TREE` and no census run, only three in-process `read_ci_jobs` calls.
No path above is on the `watch:` list of the kickoff manifest, memory/guides/SESSION-KICKOFF.md, so no
manifest re-stamp is owed; the memory-tree kit's version constant and its `gov:kit` marker are the
lander's, and no generated map output is listed, the pass running its generator.

### Alternatives rejected

- **Refusing only the jobs whose inherited text holds a publish verb.** The census cannot read the
  referenced text, so that is a guess, as 71's section 4 rejects it.
- **Reading `default:` as a job of its own.** A refused `default:` row leaves every real job `importable`,
  which is the bypass.
- **Joining every `default:` child to every job, so 71's per-job test reads them.** It would run unit
  51's refusal patterns over `image:` and `cache:` values too, changing grades 63 settled, and give each
  hit 71's per-job reason, which does not say the text came from `default:`.
- **A second copy of 71's line test for `default:`.** Two tests drift; one lifted function is the seam.
- **Separate scratch trees, as rev-2 had.** Each costs a census run for a text `read_ci_jobs` grades in
  process, and `FX_CI_TREE`'s `default:` cannot hold a hit without refusing 63's and 71's jobs.

## 5. Production-readiness checklist

- security — closes the import of a publish injected through any child of `default:`; deny by default.
- perf / scale — one more block walked per GitLab file.
- error / empty / loading states — unchanged from 63 and 71; a file with no job head yields no practice.
- observability — each refusal names the key and the `default:` child holding it.
- risks — a file whose `default:` uses `!reference` for a harmless step refuses every job, and
  `tools/memory-tree/adopt_program.py#run_practices` refuses an `import` of a refused job, so the owner
  rules it `translate`, `alongside` or `retire`.
- testing — S4's cases under `adopt_program.py --fixture --plant ci-census`.
- migration — none: a census record already written keeps its state; a re-run at a new SHA re-reads.
- user docs — `help/adopt.md`'s `ci-job` row, S5.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs, its
  `TOOL-dLinkedLibrary-76 AC1` case prints `held`: the `!reference` text's `test` reads
  `opaque step !reference default:before_script`.
  Red when: the hit names no `default:` child, as at 71's tip, where 71's per-job test gives
  `opaque step !reference [.publish, script]`, or reads no reason, as at the head's reader.
  cost: three in-process `read_ci_jobs` calls inside the plant's time, held in the `adopt program
  selftest` row of `tools/run-gates/selftest-budgets.txt` (DERIVED by that row).
- **AC2** — When the same plant runs, its `TOOL-dLinkedLibrary-76 AC2` case prints `held`: the merge-key
  text's `test` reads `opaque step << default:<<`.
  Red when: a merge key under `default:` passes, as at the head's reader and at 71's tip.
- **AC3** — When the same plant runs, its `TOOL-dLinkedLibrary-76 AC3` case prints `held`: the readable
  text's rows are `test` at None alone, so the anchor `&setup` is no hit and `default:` has no row.
  Red when: the refusal reaches a `default:` with no indirection, or `default:` is graded as a job;
  staged by `default` removed in process from `GITLAB_KEYS`, which gives `default` a row.
- **AC4** — When `grep -n 'under .default:. refuses every job' help/adopt.md
  tools/memory-tree/adopt_program.py` runs at this pass's tip, it prints the `ci-job` row of
  `help/adopt.md` and a docstring line; at the pass base it prints nothing.
  Red when: the page names the job-level keys alone.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `docs` · `kit epoch (shipped bytes move, the version moves)` · `adopt program selftest`

`python tools/check-spec-tokens.py --legs-for tools/memory-tree/adopt_program.py help/adopt.md` at
`ec09996f4` gives broad guards only, so the join owes no leg. The line names the legs the change reads:
the lexicon for `read_opaque_step` and `FX_CI_GITLAB_DEFAULTS`, the docs leg for `help/adopt.md`, the kit
epoch for the kit's shipped bytes, and unit 47's leg, which runs the `ci-census` plant. No budget row
moves, so the budget leg is not named.

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 · the `ci-census` plant's three in-process `default:` texts; AC1 is red at the head's reader and by its reason at 71's tip, AC2 red at both, AC3 staged by `default` removed in process from `GITLAB_KEYS` · none

What the arm does not check: the texts are block-style with the hit below the `default:` line, so a hit
on that line itself or in flow style is not observed here (unit 83); a child of `default:` other than
`before_script` and `<<` is read by the same lifted test and not planted; and the cases grade
`read_ci_jobs`, not the census record a scratch tree would write.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 65 to 74, id 32 (HIGH, item
  H2).
- rev-2 · 2026-10-27 · section 3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-83, TOOL-dLinkedLibrary-84, TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.
- rev-3 · 2026-12-08 · section 1 · section 2 preconditions, S1 to S5 · section 3 · section 4 · section 5 ·
  section 6 AC1 to AC4 · section 7 · section 10 · re-aligned to `ec09996f4` by the brief
  2026-12-08-prompt-TOOL-dLinkedLibrary-76-alignment-brief, items R1 to R3 and its closing bullets;
  `git log 5fede642..ec09996f4` over `tools/memory-tree/adopt_program.py` and `help/adopt.md` names
  units 8, 9, 10, 47, 51 and 63. R1: the preconditions are written out, each landed by unit 8, 51, 63 or
  47, and 71's test and `derive_ci_file_refusal` named as built before this unit, the pass stopping
  without them; divergences named: 71 S1 already refuses a `!reference` or alias in a
  `GITLAB_DEFAULT_KEYS` child through 63's join, so S1 consumes 71's test and AC1 is red at 71's tip by
  its reason alone; S3's readable set is built by units 8 and 63, so AC3 is a staged regression check.
  R2: S1 lifts 71's line test into `read_opaque_step` and runs it over every `default:` line; S2 calls
  71's `derive_ci_file_refusal` after 71's `include:` test, defines `<child>` by 63's `least` indent and
  spells AC2 in S2's full form `opaque step << default:<<`; S4's scratch trees become the in-process
  texts of `FX_CI_GITLAB_DEFAULTS`, the anchor before its alias and an `&setup` anchor in the readable
  text; S5 adds the docstring lines and places the sentence after 71's clause. R3: every S-item cites
  the symbols units 51 and 63 landed by path and symbol; no constant, function, plant job,
  `FX_CI_STATES` key or help clause of 71, 72 or 73 is minted; the budget row does not move, no job
  joining `FX_CI_TREE`. Cites re-spelled by path and symbol, the section sign by name; no watched path,
  no generated output, no kit version; the leg line is re-derived by `--legs-for`, gaining the lexicon,
  docs, kit epoch and unit 47's leg. No new fork. Hand-offs: unit 83's "S4's plant trees" and unit
  86's are now in-process texts; unit 86's S5, S6 and S7 (`default:<<`, AC2's full string, the route
  through 71's one file-wide function) are met at this pass and stand as regression checks at 86's;
  unit 84 reads S2's refusal through `derive_ci_file_refusal`; no Edges mirror moves.

## 10. Reuse audit

The seam extended is 71 S1's per-job indirection test inside `TOOL-dLinkedLibrary-8`'s `ci-job` census
in `tools/memory-tree/adopt_program.py`, lifted into the nested `read_opaque_step` of
`tools/memory-tree/adopt_program.py#read_ci_jobs` and run over `default:`'s block, which 63's GitLab
branch already finds; the file-wide refusal is 71 S2's `derive_ci_file_refusal`, and the cases follow
63's in-process `tools/memory-tree/adopt_program.py#FX_CI_DEFAULT`. `python
tools/codebase-map/reuse_lookup.py "refuse a gitlab job whose default block carries a reference tag or
alias"` ranked `build_reference_index`, `CensusRefused`, `ScopeRefused` and `default_kits`, none a CI
reader, so no existing seam fits beyond the census being extended.

Recall terms used: `python tools/memory-recall/query.py "how does a census refuse a ci job whose text or credentials come from a block it does not read" --terms "census ci-job refused opaque step credentials default variables block scalar fold header promoted"`
