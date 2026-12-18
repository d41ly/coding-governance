# TOOL-dLinkedLibrary-78 — the CI census folds a `>` block as YAML folds it and joins a continued command before matching

**Status:** CLOSED · rev-3 · 2026-12-08 · node d · Tier-2 · base 5fede642 · streams tooling · order 24 · advances TOOL-dLinkedLibrary-26

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md](../build/2026-10-26-build-TOOL-dLinkedLibrary-1-agent-ledger.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 |
| [2026-10-27-build-TOOL-dLinkedLibrary-78-deviation-781.md](../build/2026-10-27-build-TOOL-dLinkedLibrary-78-deviation-781.md) | deviation | — |
| [2026-12-08-build-TOOL-dLinkedLibrary-78-acceptance-ledger.md](../build/2026-12-08-build-TOOL-dLinkedLibrary-78-acceptance-ledger.md) | log | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-113 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-78-1-prompt-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-78-1-prompt-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-78-2-spec-writer.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-78-2-spec-writer.md) | log | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-78-build-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-78-build-brief.md) | journal | — |
| [2026-12-08-prompt-TOOL-dLinkedLibrary-78-rev3-brief.md](../prompts/2026-12-08-prompt-TOOL-dLinkedLibrary-78-rev3-brief.md) | journal | — |
| [2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md](../reviews/2026-10-27-review-TOOL-dLinkedLibrary-75-spec-audit.md) | spec-audit | TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round1.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |
| [2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md](../reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md) | diff-review | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-40 TOOL-dLinkedLibrary-41 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-54 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-56 TOOL-dLinkedLibrary-57 TOOL-dLinkedLibrary-58 TOOL-dLinkedLibrary-59 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-66 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-68 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-75 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-92 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-97 TOOL-dLinkedLibrary-98 TOOL-dLinkedLibrary-99 TOOL-dLinkedLibrary-100 TOOL-dLinkedLibrary-101 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of units 65 to 74
(`memory/builds/dLinkedLibrary/reviews/2026-10-27-review-TOOL-dLinkedLibrary-65-spec-audit.md`) confirmed
finding **id 35 at HIGH**, report item **H4**. No other id shares the item; id 34, item H3, is the header
half of the same reader and its own unit, `TOOL-dLinkedLibrary-77`.

The census reads a job's text line by line: `read_block` keeps each line apart and
`tools/memory-tree/adopt_program.py#derive_ci_line` folds one line. YAML folds a `>` block's same-indent
lines into one line, and a shell joins a line ending in a backslash to the next. So `script: >` holding
`npm` then `publish` runs `npm publish`, and so does `run: |` holding `npm \` then `publish`; the census
matches `npm` and `publish` apart, no pattern fires, and the job grades `importable`. Section 2's probe
finds the gap open at the head and at `TOOL-dLinkedLibrary-76`'s pass commit, so no S-item is held and the
unit is not retired.

This unit turns a block's lines into the commands the job runs before any pattern is matched: YAML's fold
first, the shell's continuation second. It repairs `TOOL-dLinkedLibrary-73` and builds one step after it
(order 24).

## 2. Scope (IN)

Preconditions this unit calls and does not build, each re-read at the run branch's head `5be88fb48` and at
`TOOL-dLinkedLibrary-76`'s pass commit `200fe564a`, merged as `e12e9418b`; `git diff 200fe564a 05b80b496 --
tools/memory-tree/adopt_program.py` is empty. Landed by `TOOL-dLinkedLibrary-8`:
`tools/memory-tree/adopt_program.py#read_ci_jobs` and its nested `read_block`, which lowercases a job's
head and every following line, indentation kept, until the first line that is non-blank, no comment, and
indented no deeper than the head. The `default:` reader of the same function indexes `lines` by
`len(read_block(at))`, and `tools/memory-tree/adopt_program.py#read_ci_grant` and the Azure `extends:` read
consume `read_block` too. Landed by `TOOL-dLinkedLibrary-51`: `derive_ci_line`,
`tools/memory-tree/adopt_program.py#CI_REFUSE_PATTERNS`, `npm publish` among its entries, the nested
`read_job_refusal`, which matches the patterns over `derive_ci_line` of `read_block(i) + joined`, and the
plant's `tools/memory-tree/adopt_program.py#FX_CI_TREE`, `tools/memory-tree/adopt_program.py#FX_CI_STATES`
and `tools/memory-tree/adopt_program.py#check_ci_census_plant`. Landed by `TOOL-dLinkedLibrary-63`: `joined`,
the lines of `default:`'s `tools/memory-tree/adopt_program.py#GITLAB_DEFAULT_KEYS` children, each read by
`read_block`. Landed by `TOOL-dLinkedLibrary-72` (`b485c5a2a`): the nested `read_parent_key`. Landed by
`TOOL-dLinkedLibrary-71` (`a1722d0d2`) and lifted by `TOOL-dLinkedLibrary-76` into the nested
`read_opaque_step`, with a file-wide `default:` test: the GitLab indirection refusals, unchanged here.
Landed by `TOOL-dLinkedLibrary-73` (`3d46d5f91`) as plants only: `FX_CI_TREE`'s `blank-script`,
`item-script` and `blank-run` jobs and `FX_CI_STATES`' keys `TOOL-dLinkedLibrary-73 AC1` and `AC2`; no
block-scalar reader exists, and `read_block`'s indentation is the extent.

Divergences, probed in process by `read_ci_jobs` over S4's texts, one job each, DERIVED 2026-12-08,
re-derived by the same call over `git show <rev>:tools/memory-tree/adopt_program.py`:

| S4 text | `5be88fb48` | `200fe564a` |
|---|---|---|
| GitLab `script: >`, `npm`, `publish` | None | None |
| GitHub `run: \|`, `npm \`, `publish` | None | None |
| GitLab `script: >`, `npm`, empty line, `publish` | None | None |
| GitLab item `- npm`, deeper `publish` | None | None |

Rows one, two and four are the gap; row three is already right and AC3 guards it. Rev-2's S1 and S2 cited
73 S1 and S2 as a block-scalar reader; they restate below as a step on `read_block`'s lines.

- **S1** — The fold. A nested `derive_block_lines(i)` of `read_ci_jobs` returns `read_block(i)`'s lines
  with each `>` block folded and each continued line joined (S2), and S3's key or None. A block opens on
  a header line: after an optional `- `, an optional `<key>:` and optional `&anchor` and `!tag`
  properties, `|` or `>` with at most two indicators and an optional ` #` comment. Its lines are those
  below the header up to the first non-empty line indented no deeper than the header's line; its
  indentation is the least of its non-empty lines'. In a `>` block, consecutive non-empty lines at that
  indentation join into one line, one space between, keeping the first's indentation; an empty line ends
  the run and stays; a deeper line joins nothing. `read_job_refusal` matches over `derive_ci_line` of the
  job's `derive_block_lines` and of `joined`, now built from each child's `derive_block_lines`;
  `read_block` is unchanged, since the `default:` reader indexes `lines` by its length. Observed by AC1
  and AC3.
- **S2** — The continuation. In every block, after S1, a line ending in an odd count of backslashes
  joins its block's next line: the whitespace before the backslash, the backslash, the break and the
  next line's leading whitespace become one space, repeated while the joined line still ends so; a
  block's last line ending so joins nothing. The join runs before `derive_ci_line` and
  `CI_REFUSE_PATTERNS`. Observed by AC2.
- **S3** — A scalar continued on a later line. Outside every block, a line holding a key's or a list
  item's inline scalar, other than a header, whose next non-empty line is indented deeper and opens
  neither a list item nor a key, a `<name>:` then a space or the line's end after an optional `- `, is a
  split scalar. Its key is the key that line opens, else `read_parent_key` of that line. After
  `CI_REFUSE_PATTERNS` finds no hit and before every dialect's own tests (F3), a split scalar in the job's
  block, else in a `joined` child, refuses the job as `refused: unreadable multi-line scalar <key>`.
  Observed by AC4.
- **S4** — The plants. `FX_CI_TREE`'s `.gitlab-ci.yml` gains jobs `fold-script`, whose `script: >` holds
  `npm` and `publish` at one indent; `fold-tagged`, whose `script: &ship >- # ship` holds the same;
  `fold-blank`, whose `script: >` holds `npm`, an empty line and `publish`; and `split-item`, whose
  `script:` list item `- npm` continues on a deeper line `publish`. Its `.github/workflows/ci.yml` gains a
  job `continued-run` whose step `run: |` holds `npm \` then a deeper `publish`. `FX_CI_STATES` gains the
  keys `TOOL-dLinkedLibrary-78 AC1` to `AC4` as section 6 states them; the comments above `FX_CI_TREE` and
  `FX_CI_STATES` and the docstring of `check_ci_census_plant` name this unit's criteria; the check's code
  is unchanged. Observed by AC1 to AC4.

## 3. Non-goals (OUT)

- The header forms unit 77's plants pin: `TOOL-dLinkedLibrary-77` builds no header reader, and S1's
  header test reads its forms as they stand.
- The block's extent: `read_block`, unchanged.
- A scalar begun on its own line under a valueless key, and comment or blank continuation lines (F4):
  unit 86 S3 reads the comment and blank half.
- Shell quoting beyond a trailing backslash: a census that matches verbs does not parse the shell.

### Edges

- **consumes-from** `TOOL-dLinkedLibrary-73` — the per-line reading of `read_block`'s lines the plant jobs pin, which S1 folds and S2 joins before matching (id 35)
- **hands-off** `TOOL-dLinkedLibrary-86` — S2's continuation and S3's split-scalar refusal, which unit 86 reads with CRs stripped, exempts comment-only lines from and documents (ids 17, 29 of the spec audit of units 75 to 80)

## 4. Design

### Evidence

- `tools/memory-tree/adopt_program.py#read_ci_jobs`: the nested `read_block` appends `ln.lower()` per line
  and joins none; `read_job_refusal` reads `[derive_ci_line(ln) for ln in read_block(i) + joined]` and
  tests `any(p in ln for ln in block)`, one line at a time.
- `derive_ci_line` folds a line's leading `git` options and strips `npx`-style prefixes; it joins no lines.
- YAML 1.2.2's folded style (section 8.1.3): line folding joins non-empty lines with a space, an empty
  line becomes a line break, and more-indented lines are not folded.
- Joining is monotone: every substring of a line is a substring of the line it joins into, so a misread
  fold or join can add a refusal and never drop one.

### A block after S1 and S2

```yaml
fold-script:
  script: >
    npm
    publish            # S1: folded to "npm publish"; refused: npm publish
continued-run:
  run: |
    npm \
      publish          # S2: joined to "npm publish"; refused: npm publish
```

### Rollout

Order 24 beside `TOOL-dLinkedLibrary-77`. Both write `tools/memory-tree/adopt_program.py`, so
BUILD-METHOD M6's clause 1 sequences the passes; unit 77 adds plants only and this unit owns the step from
a block's lines to its commands. The job names and the `TOOL-dLinkedLibrary-78 AC<n>` keys are this unit's
alone. The `adopt program selftest` row of `tools/run-gates/selftest-budgets.txt` does not move: the plant
keeps one tree and one census run.

### Files touched (estimate)

- `tools/memory-tree/adopt_program.py`: S1 to S4

### Alternatives rejected

- **Folding inside `read_block`.** The `default:` reader indexes `lines` by `len(read_block(at))`, so a
  shorter list would misplace every `default:` child.
- **Matching each pattern across a line break.** Every pattern of `CI_REFUSE_PATTERNS` would need a
  multi-line form, and a fold can also split an option from its verb, which `derive_ci_line` then misses.
- **Reading a multi-line plain scalar by folding it.** The census stays a text reader; refusing the job
  holds deny by default without reading it (F2).

## 5. Production-readiness checklist

- security — closes the bypass of the publish refusal by a folded block, a continued command or a scalar
  split over lines.
- perf / scale — one pass over a job's lines.
- error / empty / loading states — a block ending in a backslash joins with nothing and ends there.
- observability — a refusal names the folded command's verb, as `CI_REFUSE_PATTERNS` holds it, or the key
  of the split scalar.
- risks — a job whose command is a multi-line plain scalar, or a flow collection split over lines, is
  refused; the owner may rule it in.
- testing — S4's plants under `python tools/memory-tree/adopt_program.py --fixture --plant ci-census`.
- migration — none: a census re-run at a new SHA re-reads.
- user docs — none here under `help/`: unit 86 S3 names the refusal on the census page, and folding is
  YAML's own.

## 6. Acceptance criteria

- **AC1** — When `python tools/memory-tree/adopt_program.py --fixture --plant ci-census` runs, its
  `TOOL-dLinkedLibrary-78 AC1` case holds: the GitLab jobs `fold-script` and `fold-tagged` each read
  `refused: npm publish`.
  Red when: a `>` block's lines are matched one at a time, or a header with properties is not read.
- **AC2** — When the same plant runs, its `TOOL-dLinkedLibrary-78 AC2` case holds: the GitHub job
  `continued-run` reads `refused: npm publish`.
  Red when: a backslash-continued command is matched as two lines.
- **AC3** — When the same plant runs, its `TOOL-dLinkedLibrary-78 AC3` case holds: the GitLab job
  `fold-blank` reads `importable`, its commands `npm` and `publish` kept apart.
  Red when: the fold joins lines across an empty line and invents `npm publish` (staged).
- **AC4** — When the same plant runs, its `TOOL-dLinkedLibrary-78 AC4` case holds: the GitLab job
  `split-item` reads `refused: unreadable multi-line scalar script`.
  Red when: a scalar split over lines reads `importable`.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `kit epoch (shipped bytes move, the version moves)` · `adopt program selftest`

`python tools/check-spec-tokens.py --legs-for tools/memory-tree/adopt_program.py` at `05b80b496` gives
broad guards only, so the join owes no leg; the line names the kit epoch for the kit's shipped bytes and
the leg that runs the plant.

New arm: tools/memory-tree/adopt_program.py · covers AC1 AC2 AC3 AC4 · the `ci-census` plant's `TOOL-dLinkedLibrary-78` jobs; AC1, AC2 and AC4 are red at the head's reader by section 2's probe, and AC3 is staged red by folding across an empty line · none

What the arm does not check: an indentation indicator that sets a block deeper than its first line, which
no plant holds; a continuation whose next line looks like a key, which S3 then reads as one; and a split
scalar under `default:`, which no plant holds.

## 8. Open questions

- **F1 — Which binding line does a unit the spec audit promoted carry?** Options: (a) `**Derived:**`
  naming `PLAY-dClosedLoop-2`; (b) a `part k/n` carry of the repaired unit's clause. (b) splits a clause
  unit 8 carries whole; veto 1 discards it. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the
  precedent `TOOL-dTotalRecall-40` set for this chain. widens: none · relaxes: none
- **F2 — What does the census do with a scalar continued on a later line (S3)?** Options: (a) leave it
  unread, so `- npm` and a deeper `publish` grade `importable`; (b) fold it as YAML folds a plain scalar;
  (c) refuse the job as an unreadable multi-line scalar. (b) reads a form the census keeps unread
  (BUILD-METHOD M2); (a) leaves the multi-line-command class this unit closes open for one form. RESOLVED
  (agent, 2026-10-27, delegated): (c), rung 3, the most feature-rich survivor; deny by default, as 63's F2
  settled. widens: none · relaxes: none
- **F3 — Where does S3's refusal sit among the job's tests?** Options: (a) after `CI_REFUSE_PATTERNS`
  and before each dialect's own tests; (b) before the patterns. (a) keeps a refusal naming the verb a job
  runs where one is read, as unit 51's observability states, and refuses every split scalar no pattern
  names; (b) hides the verb behind the key. RESOLVED (agent, 2026-12-08, delegated): (a). options: (a) >
  (b) · pick: (a) · admitted-by: principle.p18
- **F4 — Does S3 widen to a scalar begun on its own line, `script:` then `npm` then `publish` at one
  indent?** Options: (a) keep rev-2's deeper-line predicate and name the form in section 3; (b) widen S3
  here. (b) refuses every comment line between two list items unless comment lines are exempt, which is
  unit 86 S3's change to this one, so (b) writes a spec the brief keeps out of scope; veto 1 discards it.
  RESOLVED (agent, 2026-12-08, delegated): (a). options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, promoted from the spec audit of units 65 to 74, id 35 (HIGH, item
  H4).
- rev-2 · 2026-10-27 · §3 · the Edges block gains the bullets mirroring TOOL-dLinkedLibrary-86, promoted from the spec
  audit of units 75 to 80; nothing else moved.
- rev-3 · 2026-12-08 · section 1 · section 2 preconditions, divergences, S1 to S4 · section 3, Edges
  consumes-from payload · section 4 · section 5 · section 6 AC1 to AC4 · section 7 · section 8 F2, F3, F4 ·
  section 10 · re-aligned to `5be88fb48` and `200fe564a` by the brief
  2026-12-08-prompt-TOOL-dLinkedLibrary-78-rev3-brief. A1: units 71, 72 and 73 merged, 76's pass commit
  read; 73 landed plants only, so every "73 S1" and "73 S2" cite restates to `read_ci_jobs`' nested
  `read_block`, `read_job_refusal`, `joined` and `read_parent_key` by path and symbol. A2: S4's four texts
  probed in process at both revisions, rows DERIVED in section 2; the gap is open, so the unit is not
  retired; S1 and S2 restate as `derive_block_lines`, a step on `read_block`'s lines ahead of
  `derive_ci_line` and `CI_REFUSE_PATTERNS`, outside `read_block` because the `default:` reader indexes by
  its length; S2's join also drops the whitespace before the backslash, so `npm \` reads `npm publish`
  with one space; S3 restates against the reader, its key by `read_parent_key`. S1 now owns a header test
  for both block styles, since unit 77 builds none; S4 names its jobs and keys, AC1 adds a header with
  properties. New forks F3 and F4. The Edges hands-off to unit 86 is unchanged, and no mirror moved.

## 10. Reuse audit

The seam extended is `tools/memory-tree/adopt_program.py#read_ci_jobs`: its nested `read_block`, whose
lines the new step reads, `read_parent_key`, which names S3's key, and `read_job_refusal`, which matches
the step's lines through `derive_ci_line`. `python tools/codebase-map/reuse_lookup.py "fold a yaml folded
block scalar and join backslash continued lines"`, run at rev-1, ranked `check_line`, `render_line`,
`parse_conf_line` and `unfenced_lines`, none a YAML or shell line joiner, so no existing seam fits beyond
the census's reader.

Recall terms used: `python tools/memory-recall/query.py "how does a census refuse a ci job whose text or credentials come from a block it does not read" --terms "census ci-job refused opaque step credentials default variables block scalar fold header promoted"`
