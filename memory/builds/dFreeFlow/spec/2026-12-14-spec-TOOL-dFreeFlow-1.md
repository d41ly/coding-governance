# TOOL-dFreeFlow-1 — the drag census: what slows the spec, build and review flow, measured from history and each drag disposed

**Status:** CLOSED · rev-1 · 2026-12-14 · node d · Tier-1 · base c9e179d5 · streams tooling · records-only · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dFreeFlow-1-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-disposition-1.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-disposition-1.md) | disposition | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-drag-census.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-drag-census.md) | research | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-drag-census.py](../build/2026-12-14-build-TOOL-dFreeFlow-1-drag-census.py) | research | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-override-1.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-override-1.md) | override | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-pass-leg-fix.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-pass-leg-fix.md) | research | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-replay.py](../build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py) | journal | — |
| [2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-runlog-5d74291e.md) | log | TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 TOOL-dFreeFlow-13 TOOL-dFreeFlow-14 TOOL-dFreeFlow-15 |
| [2026-12-14-build-TOOL-dFreeFlow-1-widen-1.md](../build/2026-12-14-build-TOOL-dFreeFlow-1-widen-1.md) | widen | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-10-session.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-10-session.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-2-orienter.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-2-orienter.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-3-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-3-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-4-orienter.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-4-orienter.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-5-prompt-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-5-prompt-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-6-spec-writer.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-6-spec-writer.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-7-session.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-7-session.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-8-session.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-8-session.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-9-session.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-9-session.md) | log | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-brief.md) | research | TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-followup-bar-suites.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-followup-bar-suites.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-followup-card-kickoff.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-followup-card-kickoff.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-followup-commit-checks.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-followup-commit-checks.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-followup-spec-writer-fold.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-followup-spec-writer-fold.md) | research | — |
| [2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief.md) | research | TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 |
| [2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dFreeFlow-1-closing-diff-review-round1.md) | diff-review | TOOL-dFreeFlow-2 TOOL-dFreeFlow-3 TOOL-dFreeFlow-4 |

<!-- /gen:spec-records -->

## 1. Goal

The prompt names two drags and suspects more. This unit measures the spec, build and review flow
from git history at one pinned commit, with an instrument committed under this build's `build/`
folder that prints the same numbers whenever it is re-run at that commit. Every drag it ranks
beyond the two the prompt names gets one disposition: a unit of this build, or an ask. It owns
the brief's D6 and T7.

## 2. Scope (IN)

- **S1** — A read-only Python instrument, the census, reading every input from git objects at one
  commit, `--at <rev>` (default `HEAD`), resolved to its full sha and printed first. Its population
  is the builds whose README front matter reads `opened:` on or after `--since` (default
  `2026-09-01`). Observed by AC1, AC7 and AC8.
- **S2** — Builder hand-backs per unit, by three arms, and their cause by kind. Observed by AC3.
- **S3** — Re-dispatches per unit, from the `dispatch` rows of each build's run-state files, split by
  whether the unit's spec moved between two rows. Observed by AC3.
- **S4** — Builder handoff renders per unit, renders past the first and their split by whether the
  spec moved between two renders; and each render's line mix of spec, card and the rest. Observed by
  AC1, AC2 and AC3.
- **S5** — Prompt-writer cycles against role spawns, by the role each cycle framed; spec-audit rounds
  per build; and the wait from a unit's spec commit to its first pass commit. Observed by AC3 and AC4.
- **S6** — The ranked drags: every history-measured drag and the five this run's opening met, ranked
  by count. Observed by AC4 and AC6.
- **S7** — Determinism: two runs at one commit print identical bytes. Observed by AC4.
- **S8** — The census record: a `research` record beside the instrument holding the instrument's
  output verbatim and the sha it ran at. Observed by AC5.
- **S9** — One disposition per ranked drag in the record: a unit of this build, a new unit for the
  main loop to add, or an ask filed in this build's backlog. Observed by AC6.

## 3. Non-goals (OUT)

- No edit under `tools/`, `skills/`, the charter template or `WIRE-INTO-PROJECT.md`. A drag the census
  finds is fixed by a unit, never in this pass.
- No change to the deviation join, its population, its record grammar or its predicate
  `DIVERGENCE`. Units 2 and 3 own those; this unit only measures what that predicate misses.
- No gate leg, no manifest row and no suite: the census is a record, not a check.
- The builder does not run the unattended driver's rescope verb and does not spec an added unit.
- No owner question. A drag whose disposition the rule below cannot decide is an ask.
- No spec-audit, closing-review or prompt-writer protocol change (the brief's Non-goals), except as
  a disposed drag that a later unit takes.

### Edges

- **hands-off** `TOOL-dFreeFlow-2` — the fix of the hand-back drag the census ranks.
- **hands-off** `TOOL-dFreeFlow-3` — surfacing at the close the deviations that replace hand-backs.
- **hands-off** `TOOL-dFreeFlow-4` — the fix of the handoff size and re-render drags the census ranks.
- **hands-off** external — the main loop records the rescope add of each drag the record disposes as
  a new unit, and the spec writer specs that unit.

## 4. Design

### The inputs, all at the `--at` commit

| Input | Read by |
|---|---|
| tracked paths under `memory/builds` | one `git ls-tree -r -z --name-only <sha>`, through `tools/memory-tree/tree_lib.py#read_git_output` |
| file texts | `tools/memory-tree/tree_lib.py#read_blobs_at`, one batch per call, `(sha, path)` pairs |
| `.memory-tree.conf` | its text at the sha, parsed by `tools/memory-tree/tree_lib.py#parse_conf`, for `FAMILIES` and `ROUTED_PATHS` |
| commits, their paths, dates, subjects and `Pass:` trailers | `tools/memory-tree/routed_commits.py#read_routed_commits` with `[sha]` and no `held` |
| each unit's first pass | `tools/memory-tree/deviation_join.py#read_first_passes` over those commits, with `read_commit_times` |
| a spec's unit id | `tools/memory-tree/tree_lib.py#parse_spec_h1` |
| a spec's revision log | `tools/memory-tree/design_lib.py#read_rev_log` |
| a record's first `**Serves:**` line | `tools/memory-tree/tree_lib.py#extract_head_lines` and its `BIND_RE` |
| a role handoff's marker and fact lines | `tools/roles/roles_lib.py#extract_unfenced_marker`, `FACT_RE` and `read_unfenced_lines` |

The working tree is never read for data. The readers are imported from the checkout the census
runs in, so a re-run at the recorded sha with the same instrument prints the same bytes.
Committer dates order everything, as the first-pass rule does. A path's adding commit is the
oldest commit in the log touching it.

The population is every build folder whose `README.md` at the sha opens with a front-matter block
holding `opened: <date>` on or after `--since`. The instrument reads that one key with its own
anchored regex, because `gen_build_index.py#parse_front_matter` reads a working-tree path. A build
README without the key is counted apart and left out. A unit is a spec of a population build whose H1
defines an id.

### The measures

**Hand-backs (S2).** Three arms, each counted per unit:

| Arm | Member |
|---|---|
| revision record | a record under `prompts/` whose `### Goal` section holds `DIVERGENCE:`, its unit the first id of its `**Serves:**` line; the subset `deviation_join.py#DIVERGENCE` matches, the Goal opening with the token, is printed beside it |
| role sequence | a `gov-builder` handoff record whose next record, among the unit's `gov-builder` and `gov-spec-writer` handoff records ordered by sequence number, is a `gov-spec-writer` record |
| revision log | a revision-log entry numbered rev-2 or above whose text matches `diverg`, any case |

A role handoff record is a `prompts/` file named `<date>-prompt-<unit id>-<n>-<role>.md` carrying a
`gov:handoff` marker outside a fence; `n` orders it, ties by file name. A unit's hand-backs are the
largest of its three arm counts, a lower bound, because one hand-back can leave a trace in every arm.

**Causes (S2).** The text of each revision-record Goal section and each revision-log member is
matched against `CAUSE_TERMS`, any case, and counted under every kind it matches, or under `other`
when it matches none. The classification is lexical, and the record says so.

| Kind | Terms |
|---|---|
| `path` | `\bpaths?\b`, `\brenamed\b`, `\bmoved\b` |
| `symbol` | `\bsymbols?\b`, `\bfunctions?\b`, `\bsignatures?\b` |
| `count` | `\bcounts?\b`, `\bfigures?\b`, `\bnumbers?\b` |
| `line` | `\blines?\b`, `\bblobs?\b`, `\bpin(?:s\|ned)?\b` |
| `files-touched` | `files[ -]touched`, `\bwrite set\b` |
| `hook` | `\bhooks?\b`, `scratch-guard`, `spawn-guard`, `\brefus(?:ed\|es\|al)\b` |

**Re-dispatches (S3).** A dispatch row is a line of a build's `RUN.md` or rotated `RUN.*.md` (the
file grammar `deviation_join.py#RUN_FILE`) matching `DISPATCH_ROW`,
`^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z) dispatch · item [0-9a-f]+ (\S+) ·`. Each row after a unit's
first is a re-dispatch, `spec moved` when a commit touching the unit's spec has a committer time after
the previous row's and at or before this row's, else `spec unmoved`.

**Renders and their line mix (S4).** A render is a role handoff record whose marker role is
`gov-builder`, read at its adding commit. Each render after a unit's first is `spec moved` or `spec
unmoved` by the same rule over the two renders' adding commits. Where both renders carry an
`input:spec` fact and a `card:` fact, a `spec unmoved` pair whose card keys differ is also counted
`card moved`. The line mix splits a render's lines by block. A block runs from a level-one to
level-three heading outside a fence to the line before the next such heading. The `spec` part is
the blocks headed `### input:spec`. The `card` part is the blocks headed `## Card` or `### card:`
followed by any key. The rest is everything else, the lines above the first heading included.

**Prompt-writer cycles, audit rounds and waits (S5).** A cycle is a `gov-prompt-writer` handoff
record, its destination the role of the unit's next role handoff record by sequence number, or
`none`. Role spawns are every other role handoff record. An audit round is a `reviews/` record whose
`**Serves:**` kind is `spec-audit`, its round the number after `-round` in its file name, else 1.
The wait of a unit is the whole minutes from its spec's adding commit to its first pass. A unit with
no first pass, or whose first pass precedes its spec, is counted apart.

### The output and the ranking

The census prints Markdown to stdout: the `at <sha>` line, a `since` line with the build and unit
counts, one section per measure with population totals, a per-build table, and `## Ranked drags`.
Rows are sorted by explicit keys. No set is iterated unsorted, and no clock, host or path outside the
repository is printed. `--unit <id>` prints only the `at` line and that unit's rows.

A drag's count is the number of extra rounds it added: an agent spawn, a dispatch or a review round.
Ranking is by count descending, then by key.

| Key | One occurrence | Home if not new |
|---|---|---|
| `handback` | a unit hand-back | `TOOL-dFreeFlow-2` |
| `redispatch-spec-moved` | a re-dispatch after its spec moved | `TOOL-dFreeFlow-2` |
| `redispatch-spec-unmoved` | a re-dispatch with its spec unmoved | none |
| `rerender-spec-moved` | a render after its spec moved | `TOOL-dFreeFlow-2` |
| `rerender-spec-unmoved` | a render with its spec unmoved | `TOOL-dFreeFlow-4` |
| `prompt-writer` | a prompt-writer cycle | none |
| `audit-round` | a spec-audit round past the first | none |

The five drags of this run's opening are the declared table `OPENING_DRAGS`, each with its
statement and source. `open-placement` takes its count from the prompt-writer cycles whose
destination is `gov-orienter`. Each of the other four counts 1, from this run alone.

| Key | Statement | Source |
|---|---|---|
| `open-route` | an item work order cannot spawn before a build routes a unit | the spec brief, unit 1 |
| `open-placement` | placement costs a prompt-writer cycle | the spec brief, unit 1 |
| `open-return` | the harness's hand-back tool leaves no plain-text return for the framing and placement verbs | the spec brief, unit 1 |
| `open-fence` | a fenced prompt copy trips unattended check 119 | a `Decided:` trailer of `71ac11eeb` |
| `open-kickoff` | every commit after the README-creating one waits on a kickoff that runs only after preflight | a `Decided:` trailer of `71ac11eeb` |

The wait and the line mix are reported and not ranked: they are the symptoms the counted drags cause.

### The record and the dispositions

The builder writes the record's head through the record door, then fills its body:

```bash
python tools/memory-tree/gov_record.py new research --build dFreeFlow --unit TOOL-dFreeFlow-1 \
  --title "<title>" --caused-by TOOL-dFreeFlow-1 --name <pass date>-build-TOOL-dFreeFlow-1-drag-census
```

`## Measurements` holds the census output at the builder's `HEAD`, verbatim, between the lines
`<!-- census:begin -->` and `<!-- census:end -->`. `## Dispositions` holds one row per ranked drag:
key, count, disposition and reason. A disposition is exactly one of these:

- `unit <id>`: the drag's home in the table above, an existing unit of this build.
- `add`: the fix is contained in one shipped kit, its count comes from history rather than from this
  run alone, and it passes the unattended protocol's §11 test. The row names the kit and the
  mechanism, and the main loop mints the id at its rescope row.
- `ask <id>`: anything else. The ask is filed by `gov_record.py new ask --build dFreeFlow --family
  TOOL`, with clauses the `refuse` value of `asks.acceptance` admits, and its id is recorded.

### Inventory

| Minted | Kind |
|---|---|
| `memory/builds/dFreeFlow/build/<pass date>-build-TOOL-dFreeFlow-1-drag-census.py` | the instrument; its first comment line `# **Serves:** research TOOL-dFreeFlow-1` |
| `memory/builds/dFreeFlow/build/<pass date>-build-TOOL-dFreeFlow-1-drag-census.md` | the census record, kind `research` |
| `--at`, `--since`, `--unit` | the instrument's flags |
| `read_population`, `read_handoffs`, `measure_handbacks`, `derive_cause_kinds`, `measure_dispatches`, `measure_renders`, `measure_line_mix`, `measure_prompt_writers`, `measure_audit_rounds`, `measure_waits`, `derive_ranking`, `render_report`, `main` | functions, cell `py.function` |
| `CAUSE_TERMS`, `OPENING_DRAGS`, `DISPATCH_ROW` | constants |

Every function name was asked of `tools/lexicon/lexicon.py --suggest <name> --as py.function`, which
answered OK for each.

### What it does not see

A hand-back that left no revision record, no role sequence and no revision-log entry naming a
divergence. A cause worded outside `CAUSE_TERMS`. A re-dispatch for a reason other than its spec,
which `spec unmoved` lumps together. A re-render's reason when neither render carries fact keys. A
spec-audit round named without `-round`, which reads as round 1. Wall time a commit date does not
carry, and any commit history a replay rewrote. A heading inside a block's trailing lines puts those
lines in the next block, a few lines at most.

### Files touched (estimate)

- `memory/builds/dFreeFlow/build/`, the instrument, its record and the unit's acceptance ledger
- `memory/builds/dFreeFlow/BACKLOG.md`, the asks the door writes
- `memory/builds/dFreeFlow/README.md`, its generated regions re-rendered by the index generator

## 5. Acceptance criteria

The commands run from the worktree root, with these names set:

```bash
. tools/lib/resolve-python.sh && PY=$(resolve_python)
CENSUS=memory/builds/dFreeFlow/build/<pass date>-build-TOOL-dFreeFlow-1-drag-census.py
RECORD=memory/builds/dFreeFlow/build/<pass date>-build-TOOL-dFreeFlow-1-drag-census.md
SCRATCH=<the run's scratch directory, outside the repository>
```

- **AC1** — When `"$PY" "$CENSUS" --at c9e179d5` runs, it exits 0 and its first line is
  `at c9e179d518d2ca268d7cf1d23b3186d9826cf2fa`. Its renders section reads 101 builder renders over 69
  units, 17 units rendered more than once and 32 renders past the first.
  Red when: the population filter is dropped, so the one render of dNarrowedAnchor, opened
  2026-08-24, makes it 102 renders over 70 units.
  figure: PINNED at `c9e179d5` on 2026-12-14, by `git grep` over the `gov:handoff role=gov-builder`
  marker and each build's `opened:` key.
  cost: one log pass over 13,223 commits (PINNED) and one blob batch per input class.
- **AC2** — When the same output's largest-render rows are read, the first is
  `2026-11-30-prompt-TOOL-aTetheredBrood-46-5-builder` at 839 lines: 633 spec, 64 card, 142 rest.
  Red when: blocks are cut at every `###` line, fenced ones included, so the spec copy's first inner
  heading ends the spec part.
  figure: PINNED at `c9e179d5` on 2026-12-14, by a scratch probe over `read_unfenced_lines`.
- **AC3** — When `"$PY" "$CENSUS" --at c9e179d5 --unit TOOL-aTetheredBrood-4` runs, it prints
  revision record 1, of which the join's predicate matches 0, role sequence 1, revision log 0 and
  hand-backs 1. The causes are `path`, `symbol`, `files-touched` and `hook`. It prints 2 dispatches,
  1 re-dispatch `spec moved`, 2 renders with 1 past the first `spec moved`, and a wait of 74 minutes.
  Red when: the revision-record arm uses `DIVERGENCE` alone and reads 0, or the split is read from
  the spec's text at the sha instead of commit times and reads `spec unmoved`.
  figure: PINNED at `c9e179d5` on 2026-12-14. The wait runs from `d3e8e4288` to the first pass
  `a553d650b`, 4472 s.
- **AC4** — When `"$PY" "$CENSUS" --at c9e179d5 > "$SCRATCH/c1.txt"` runs twice, to two files, `cmp`
  finds them equal. The `## Ranked drags` section lists the seven history keys and the five opening
  keys, each once.
  Red when: a row order comes from a set's iteration, or a printed value reads the clock.
- **AC5** — When `"$PY" "$CENSUS" --at <the sha on the record's at line>` runs, `diff` finds its
  stdout equal to the lines of `"$RECORD"` between `<!-- census:begin -->` and `<!-- census:end -->`.
  Red when: a figure in the record is edited by hand, or the record ran at a sha it does not name.
- **AC6** — When the keys of the census's `## Ranked drags` are compared with the keys of the
  record's `## Dispositions` table, the two sets are equal, and each row reads `unit <id>`, `add` or
  `ask <id>`. `grep -c` finds each ask id in this build's `BACKLOG.md`.
  Red when: a ranked drag has no row, or an ask id names no backlog row.
- **AC7** — When `git status --porcelain` runs before and after AC1's command, the two outputs are
  equal, and `git diff --stat c9e179d5 HEAD -- tools skills` prints nothing at the pass commit.
  Red when: the census writes a cache or a scratch file in the worktree, or the pass edits a kit.
- **AC8** — When `"$PY" "$CENSUS" --at 0000000000` runs, it exits 2, its last stderr line opens
  `census:`, and its stderr holds no `Traceback`.
  Red when: an unresolved rev escapes as a traceback, or is read as an empty history and exits 0.

## 6. Gates

The close runs the plain bar once. This unit adds no gate and no suite arm: the census is observed
by the criteria above.

`memory hygiene` · `build README slot contract` · `record-kinds` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)`

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-14 · initial draft from the shared spec brief
  `2026-12-14-prompt-TOOL-dFreeFlow-1-spec-brief`, unit 1, grounded at `c9e179d5`.

## 9. Reuse audit

The seams extended, each read at the base: `tools/memory-tree/routed_commits.py#read_routed_commits`
for the one log pass; `tools/memory-tree/deviation_join.py#read_first_passes`, the first-pass rule the
join and the unattended driver share; its `DIVERGENCE` predicate, whose miss this unit counts;
`tools/memory-tree/design_lib.py#read_rev_log`; `tools/memory-tree/tree_lib.py#read_blobs_at` and
`parse_spec_h1`; and `tools/roles/roles_lib.py#extract_unfenced_marker` and `read_unfenced_lines`.
`deviation_join.py#read_population` is not taken: it reads the chain builds only, at the working tree.
`python tools/codebase-map/reuse_lookup.py "measure builder hand-backs and handoff re-renders from git
history per build"` ranked only name-stem helpers (`git`, `build`, `run_git`), none a census of the
flow. The recall probe found the dClosedLoop phase-0 revision record, which names the `prompts/`
revision record as the only hand-back trace, and the TOOL-dTrueNorth-4 population. The prior
aMeasuredDrag build measured tool CPU cost, not flow rounds, and offers no instrument to extend.

Recall terms used: `python tools/memory-recall/query.py "which earlier census measured builder divergence hand-backs, handoff renders or spec audit rounds from history" --terms "census divergence hand-back builder handoff render re-render spec-audit rounds prompt-writer cycle history instrument"`
