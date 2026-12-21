# TOOL-dLinkedLibrary-113 — the codebase-map gate and its template compared at the commit that splits them

**Status:** CLOSED · rev-1 · 2026-12-14 · node a · Tier-2 · base 3ebf5bc6 · streams tooling · order 1

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dLinkedLibrary-113-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dLinkedLibrary-113-acceptance-ledger.md) | journal | — |
| [2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md](../build/2026-12-16-build-TOOL-dLinkedLibrary-1-runlog-84129256.md) | log | TOOL-dLinkedLibrary-1 TOOL-dLinkedLibrary-2 TOOL-dLinkedLibrary-3 TOOL-dLinkedLibrary-4 TOOL-dLinkedLibrary-5 TOOL-dLinkedLibrary-6 TOOL-dLinkedLibrary-7 TOOL-dLinkedLibrary-8 TOOL-dLinkedLibrary-9 TOOL-dLinkedLibrary-10 TOOL-dLinkedLibrary-11 TOOL-dLinkedLibrary-12 TOOL-dLinkedLibrary-13 TOOL-dLinkedLibrary-14 TOOL-dLinkedLibrary-15 TOOL-dLinkedLibrary-16 TOOL-dLinkedLibrary-17 TOOL-dLinkedLibrary-18 TOOL-dLinkedLibrary-19 TOOL-dLinkedLibrary-20 TOOL-dLinkedLibrary-21 TOOL-dLinkedLibrary-22 TOOL-dLinkedLibrary-23 TOOL-dLinkedLibrary-24 TOOL-dLinkedLibrary-25 TOOL-dLinkedLibrary-37 TOOL-dLinkedLibrary-38 TOOL-dLinkedLibrary-39 TOOL-dLinkedLibrary-42 TOOL-dLinkedLibrary-43 TOOL-dLinkedLibrary-44 TOOL-dLinkedLibrary-45 TOOL-dLinkedLibrary-46 TOOL-dLinkedLibrary-47 TOOL-dLinkedLibrary-48 TOOL-dLinkedLibrary-49 TOOL-dLinkedLibrary-50 TOOL-dLinkedLibrary-51 TOOL-dLinkedLibrary-52 TOOL-dLinkedLibrary-53 TOOL-dLinkedLibrary-55 TOOL-dLinkedLibrary-60 TOOL-dLinkedLibrary-61 TOOL-dLinkedLibrary-62 TOOL-dLinkedLibrary-63 TOOL-dLinkedLibrary-64 TOOL-dLinkedLibrary-65 TOOL-dLinkedLibrary-67 TOOL-dLinkedLibrary-69 TOOL-dLinkedLibrary-70 TOOL-dLinkedLibrary-71 TOOL-dLinkedLibrary-72 TOOL-dLinkedLibrary-73 TOOL-dLinkedLibrary-74 TOOL-dLinkedLibrary-76 TOOL-dLinkedLibrary-77 TOOL-dLinkedLibrary-78 TOOL-dLinkedLibrary-79 TOOL-dLinkedLibrary-80 TOOL-dLinkedLibrary-81 TOOL-dLinkedLibrary-82 TOOL-dLinkedLibrary-83 TOOL-dLinkedLibrary-84 TOOL-dLinkedLibrary-85 TOOL-dLinkedLibrary-86 TOOL-dLinkedLibrary-87 TOOL-dLinkedLibrary-88 TOOL-dLinkedLibrary-89 TOOL-dLinkedLibrary-90 TOOL-dLinkedLibrary-91 TOOL-dLinkedLibrary-93 TOOL-dLinkedLibrary-94 TOOL-dLinkedLibrary-95 TOOL-dLinkedLibrary-96 TOOL-dLinkedLibrary-102 TOOL-dLinkedLibrary-105 TOOL-dLinkedLibrary-106 TOOL-dLinkedLibrary-107 TOOL-dLinkedLibrary-112 TOOL-dLinkedLibrary-114 TOOL-dLinkedLibrary-115 TOOL-dLinkedLibrary-116 TOOL-dLinkedLibrary-117 |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-113-build-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-113-build-brief.md) | journal | — |
| [2026-12-14-prompt-TOOL-dLinkedLibrary-113-spec-brief.md](../prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-113-spec-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

Round 2 of the closing diff review confirmed, as its finding 1, that the installed codebase-map gate
gained an `annotations.json` row its template lacked and nothing went red at that commit
(`memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md`,
disposition `gate:codebase-map kit selftest`). This unit moves the one comparison of the pair out
of the held self-test tier and into the `codebase-map gate coverage` leg, and makes that leg a
commit-time leg in this repository, so the commit that splits the pair is the commit that reds.

## 2. Scope (IN)

- **S1** — `tools/codebase-map/check_gate_coverage.py#main` gains a `--template-twin` flag. Under
  it, after the existing coverage compare, the installed gate's bytes are compared with the kit's
  `tools/codebase-map/test_codebase_map.template.py`. On a difference it exits 1 and names both
  repo-relative paths and the first line at which they differ. With the flag and an unset
  `GATE_FILE`, it refuses with exit 2, because nothing was compared. Without the flag its behaviour
  is unchanged, so an adopter's customised gate still passes. Observed by AC1 and AC2.
- **S2** — the `[gate_leg.gov]` sub-table of the `codebase-map gate coverage` row in
  `tools/codebase-map/kit.toml` gains the flag on its `argv` and a `precommit` key carrying the same
  argv, and `tools/gate-legs.json` is re-rendered from the declarations. The adopter's `[[gate_leg]]`
  row is not edited. Observed by AC3.
- **S3** — the held arm `tools/codebase-map/selftest.py#test_the_gate_and_its_template_are_byte_identical`
  and its registration line are deleted, and three fixture arms of S1 are added beside the existing
  gate-coverage arms, driven by `tools/codebase-map/selftest.py#_run_gate_coverage` with an argv.
  Observed by AC1, AC2 and AC4.
  **Readers:**
  by name: `tools/codebase-map/selftest.py` is the only file that spells the deleted arm, at its
  definition and its registration line, by a `git grep` at the base.
  by value: NO VALUE READERS — the arm returns nothing and only its own registration calls it.
- **S4** — the instance stays repaired: at the pass tip the gate and its template are byte-identical,
  as `bfb0b7ed6` left them. Observed by AC5.
- **S5** — `memory/guides/SESSION-KICKOFF.md` re-stamps its `last-audit` line, because its `watch:`
  line names `tools/gate-legs.json`. Observed by AC6.

## 3. Non-goals (OUT)

- No class gate over every tracked `*.template.*` file and its twin. The candidate predicate, run over
  the real tree at `3ebf5bc67`, selects exactly one pair (section 4, R2 table), and the charter's reuse
  rule extracts a factory at a kind's second instance, not its first.
- No byte comparison in an adopter. The adopter's gate is project-owned and may be customised; the
  flag is passed only by gov's own manifest row.
- No change to the adopter's `[[gate_leg]]` row, including no `precommit` key for adopters.
- No edit to the red-fix record or the red-fix lane. Unit 112 makes a red-fix record name the leg it
  ran, and unit 114 makes the lane refuse a fix whose leg was not seen green.
- No new coverage arm over the template alone. With S1's identity in force, coverage of the installed
  gate is coverage of the template in this repository, so a second arm would state one fact twice.

### Edges

none

## 4. Design

### The defect, as read in the tree

- In this repository the installed gate IS the kit's file: `.codebase-map.conf@89c1d0d1:21` sets
  `GATE_FILE=tools/codebase-map/test_codebase_map.py`, beside the template the adopter copies at
  `tools/codebase-map/adopt-codebase-map.sh@d316305c:381`.
- The only comparison of the two is
  `tools/codebase-map/selftest.py#test_the_gate_and_its_template_are_byte_identical`, run by the
  `codebase-map kit selftest` leg. That leg's chunk is `selftests` (`tools/gate-legs.json`), and the
  bar HOLDS a leg whose chunk is `selftests` unless `GATE_SELFTESTS` asks for it
  (`tools/run-gates/run-gates.sh@4b3a3a20:3258`). It carries no `precommit` key, so no commit runs it.
- `tools/codebase-map/check_gate_coverage.py#main` compares artifact SETS, deliberately not bytes,
  because a project may customise its gate
  (`tools/codebase-map/selftest.py#test_gate_coverage_passes_a_customised_gate`). Its leg is not held
  (chunk `declarations`) but also carries no `precommit` key.
- A manifest row's `precommit` argv runs at every commit whose staged paths trip the row's `guard`
  (`tools/run-gates/precommit.py#check_guard_trips`, `tools/run-gates/precommit.py#run_precommit`). The
  gov guard of `codebase-map gate coverage` already holds `{prefix}/codebase-map/`
  (`tools/codebase-map/kit.toml@420488cf:138`), so either file of the pair trips it.

### R1 — where the comparison runs

The comparison becomes an arm of `check_gate_coverage.py`, behind `--template-twin`, and the gov row
of its leg runs it at commit time and on the bar. The held arm goes: the comparison of the live pair
is one fact, and it lives in the leg. What the self-test keeps is a different fact, that the new arm
can red, proved on fixtures (S3).

`main` under the flag, in order:

1. The existing liveness refusal and `GATE_FILE` resolution run unchanged.
2. An unset `GATE_FILE` under the flag is exit 2, `gate-coverage REFUSED — --template-twin was asked
   for and GATE_FILE is unset, so no installed gate was compared with the template`. The unflagged
   unset state stays the named skip at exit 0.
3. The coverage compare runs unchanged and its findings are kept.
4. The installed gate's bytes are compared with `kit / "test_codebase_map.template.py"`, the kit dir
   being the directory of `check_gate_coverage.py`, as `main` already resolves it. On a difference
   the leg prints, to stderr, `gate-coverage: <gate rel> and <template rel> have diverged at line
   <n>; edit both in one commit, since the adopter copies the template`. `<n>` is the first 1-based
   line at which the two `splitlines(keepends=True)` lists differ, or the shorter length plus one.
5. Exit 1 when either check found something, each finding printed; else exit 0. The ok line under
   the flag says the gate is byte-identical to the template instead of the unflagged line's sentence
   that byte differences are not reported.

The byte compare is one function, `check_template_twin(gate_path, template_path, root)`, returning
the stderr line or `None`, with a docstring stating what it does not check (below).

### What the arm does not check

- It reads the working tree, as every `precommit` row does, not the staged blobs: a commit that
  stages one file of the pair while the other is edited and unstaged passes at commit time and reds
  on the bar.
- A commit with `--no-verify` skips it; the bar row carries the same flag, so the bar reds.
- It compares bytes, so a line-ending difference is a divergence. Both files carry `eol=lf`
  (`git ls-files --eol` at `0305f1b7e`).
- It runs only where the flag is passed, which is gov's manifest row; an adopter never runs it.

### R2 — the other template pairs

Every tracked `*.template.*` file at `3ebf5bc67`, classed by the first non-`**` `[[files]]` rule of
its kit's `kit.toml` that names it (DERIVED by a `tomllib` read of each descriptor, re-run by the
command in section 10).

| template | rule | twin in this repository | compared by | unseen? |
|---|---|---|---|---|
| `tools/codebase-map/test_codebase_map.template.py` | engine, copied by the adopter | `tools/codebase-map/test_codebase_map.py` | held arm only | yes, this unit |
| `tools/codebase-map/map_extractors.template.py` | `seed` | `tools/codebase-map/map_extractors.py` | none, by design | no: a seed is project-owned and differs by design |
| `tools/drift-audit/drift_signals.template.py` | `seed` | `tools/drift-audit/drift_signals.py` | none, by design | no: same reason |
| `tools/process-monitor/process-monitor.template.conf` | `seed` | `.process-monitor.conf` | none, by design | no: same reason |
| the four `tools/memory-tree/*.template.md` documents | `rendered` | `memory/` documents | `kit/dogfood doc parity`, chunk `declarations` | no |
| `tools/unattended/` PROTOCOL, VERBS, STOPS, ASKS, PLAYBOOK-TEMPLATE, SKILL, `playbook.fixture` and the two fixture-record templates | `rendered` | `memory/guides/` and the kit dir | `unattended skill wiring`, with a `precommit` key | no |
| `tools/workflows/REVIEW-PROTOCOL.template.md` and the four `*.template.js` | `rendered` | `memory/guides/REVIEW-PROTOCOL.md` and the kit's `*.js` | `review-protocol parity (kit vs dogfood)`, chunk `declarations` | no |
| the `SKILL.template.md` of branch-reconcile, drift-audit, lexicon, memory-recall, roles and runlog | `rendered` | `.claude/skills/<name>/SKILL.md` | each kit's adopter `--check` wiring leg, chunk `wiring` | no |
| `tools/roles/templates/work-order.template.md` | engine | none | not a pair | no: no twin is tracked |
| `coding-governance-agents.template.md` | no kit | `AGENTS.md` and the entry files | `playbook render wiring` and `agent-instructions wiring`, chunk `wiring` | no |

Only the codebase-map gate pair is copied by its adopter with no `seed` or `rendered` rule and is
compared only in the held tier. Every `rendered` pair is compared by a leg the bar runs unheld. A
`rendered` pair can still split between two bars, since only `unattended skill wiring` of those legs
carries a `precommit` key; that is the bar catching it, not an unseen divergence, and it is outside
this finding.

### Inventory

| identifier | kind | graded by |
|---|---|---|
| `--template-twin` | flag of `tools/codebase-map/check_gate_coverage.py` | `lexicon naming predicates` |
| `check_template_twin` | function in `tools/codebase-map/check_gate_coverage.py` | `lexicon naming predicates` |
| `test_template_twin_reds_a_diverged_gate` | arm in `tools/codebase-map/selftest.py` | `lexicon naming predicates` |
| `test_template_twin_passes_the_identical_gate` | arm in `tools/codebase-map/selftest.py` | `lexicon naming predicates` |
| `test_template_twin_refuses_an_unset_gate` | arm in `tools/codebase-map/selftest.py` | `lexicon naming predicates` |

The three arms call `_run_gate_coverage` with a new keyword `argv=()`, passed to `cg.main`. The
diverged fixture is the real template text with one line appended, the shape of the finding, where
the gate gained a row its template lacked. The identical fixture is the real template text. The unset
fixture passes `None` as the gate text.

### Rollout

The `tools/gate-legs.json` render is `python tools/run-gates/leg_factory.py --write`, after the
`kit.toml` edit; the manifest is generated and never hand-edited (`tools/run-gates/leg_factory.py`,
its module docstring). Unit 115's brief names `tools/codebase-map/kit.toml` too, so the two units
build one after the other, never concurrently.

### Files touched (estimate)

- `tools/codebase-map/check_gate_coverage.py`
- `tools/codebase-map/selftest.py`
- `tools/codebase-map/kit.toml`
- `tools/gate-legs.json`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, because its `watch:` line names
  `tools/gate-legs.json`
- `memory/map/generated/symbols.json`, regenerated by `gen_map.py --write`, since symbols move

### Alternatives rejected

- **The gate compares itself with its template**, in `tools/codebase-map/test_codebase_map.py`'s
  `--precommit` path. The guard would live in one of the two files it guards, so an edit deleting the
  compare from the gate is itself an unseen divergence. The charter's class rule refuses a guard that
  shares state with what it guards.
- **A repository-root class gate over every undeclared template twin.** Its population is one pair
  (R2), so it is scaffolding for a second instance that does not exist; section 3 names it out.
- **A row in `tools/memory-tree/kit-dogfood-parity.test.sh`'s `PAIRS`**, the seam the house index
  offers for shipped documents. That leg is the memory-tree kit's, its guard does not hold
  `tools/codebase-map/`, it carries no `precommit` key, and its rows render placeholders in Markdown.
- **A `precommit` key on `codebase-map kit selftest`.** It would run the whole self-test at every
  commit under its guard, which is the held tier made unheld, for one compare.
- **Detecting the twin by the template sitting beside the installed gate, with no flag.** An adopter
  whose `GATE_FILE` names the kit dir would then have its customised gate refused, against the
  contract `tools/codebase-map/selftest.py#test_gate_coverage_passes_a_customised_gate` holds.

## 5. Production-readiness checklist

- security: N/A — a read-only compare of two tracked files; no write path, input or egress.
- perf / scale: the leg's evidenced maximum is 1.0 s (PINNED, `tools/run-gates/ceiling-evidence.txt@9b44926a:49`,
  measured 2026-09-24); one byte compare of two tracked files adds no measurable cost at commit.
- error / empty / loading states: the flagged unset `GATE_FILE` is exit 2, and a `GATE_FILE` naming
  no file keeps its existing exit 2, so neither reads as a pass.
- observability: each divergence prints both paths and the first differing line.
- risks: a commit editing the pair in two commits now reds at the first; the remedy line says to edit
  both in one commit.
- testing: the three fixture arms of S3, each observed red and green by the main loop at the close.
- migration: N/A — no data, conf key or adopter file changes.
- user docs: N/A — the flag is passed only by gov's own manifest row; the module docstring's usage
  block names it, and `help/` documents no gov-internal leg argv.

## 6. Acceptance criteria

- **AC1** — When `python -c "import sys, pathlib; sys.path.insert(0, 'tools/codebase-map'); import
  selftest as s; s.test_template_twin_reds_a_diverged_gate(pathlib.Path(sys.argv[1]))" <scratch dir>`
  runs at the pass tip, it exits 0, the arm having asserted that `cg.main(["--template-twin"])` over
  the diverged fixture returned 1 with stderr naming `test_codebase_map.template.py` and the line
  number of the appended line.
  Red when: the arm is absent, the compare is skipped, or the message names no line.
  fixture: the real `tools/codebase-map/test_codebase_map.template.py`, read by the arm; the tree holds it.
- **AC2** — When the same command runs for `test_template_twin_passes_the_identical_gate` and then
  `test_template_twin_refuses_an_unset_gate`, both exit 0, the first having asserted exit 0 and the
  second exit 2 with stderr naming `GATE_FILE`, and the existing arm
  `test_gate_coverage_passes_a_customised_gate` still passes when run the same way.
  Red when: an identical gate reds, the flagged unset state exits 0, or the unflagged run starts
  comparing bytes.
- **AC3** — When `python tools/run-gates/precommit.py --list` runs at the pass tip, its
  `codebase-map gate coverage` row prints the argv `python3 tools/codebase-map/check_gate_coverage.py
  --template-twin` and a trigger naming `tools/codebase-map/`, and the leg's row in
  `tools/gate-legs.json` carries `--template-twin` on both `argv` and `precommit`.
  Red when: the row has no `precommit` key, or either argv lacks the flag.
- **AC4** — When `git grep -n test_the_gate_and_its_template_are_byte_identical -- tools` runs at the
  pass tip, it prints nothing.
  Red when: the held arm or its registration survives beside the leg's arm.
- **AC5** — When `cmp tools/codebase-map/test_codebase_map.py tools/codebase-map/test_codebase_map.template.py`
  runs at the pass tip, it exits 0.
  Red when: the pass edits one file of the pair and not the other.
- **AC6** — When `git diff <pass base> -- memory/guides/SESSION-KICKOFF.md` runs at the pass tip, it
  shows the `last-audit` line moved and no other line changed.
  Red when: the stamp is not moved, so the manifest check's staged leg refuses the commit.

## 7. Gates

`codebase-map gate coverage` · `codebase-map coverage + freshness` · `codebase-map kit selftest` · `codebase-map adopter e2e` · `kickoff-manifest ratchet` · `govkit selftest` · `policy fixtures` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

The close runs the bar once, after the last unit is terminal; no pass runs a leg or a suite.

New arm: tools/codebase-map/selftest.py · covers AC1 AC2 · `test_template_twin_reds_a_diverged_gate`, staged by deleting the `--template-twin` compare from `check_gate_coverage.py` in the worktree, so the arm's assert on exit 1 fails · none
New arm: tools/codebase-map/check_gate_coverage.py · covers AC3 AC5 · one byte appended to `tools/codebase-map/test_codebase_map.template.py` in the worktree, observed by `python tools/run-gates/precommit.py` printing the leg FAILED, then the byte removed · none

## 8. Open questions

- **F1 — Where does the gate/template comparison run so the splitting commit reds?** Options: (a) an
  arm of `check_gate_coverage.py` behind `--template-twin`, with the gov row of its leg carrying the
  flag on `argv` and a `precommit` key; (b) the gate compares itself with its template in its own
  `--precommit` path; (c) a repository-root class gate over every undeclared template twin. (b) puts
  the guard inside one of the two files it guards, so deleting the compare is itself an unseen split,
  which AC1 and the charter's class rule refuse (veto 1). (c) builds a factory for a population of one
  (R2 table), which section 3 names out (veto 1). The held arm goes either way, since the live
  compare is one fact.
  RESOLVED (agent, 2026-12-14, delegated): (a), the one survivor.
  options: (a) check_gate_coverage arm behind a gov-only flag, run at commit · pick: (a) check_gate_coverage arm behind a gov-only flag, run at commit · admitted-by: principle.p18
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from
  `memory/builds/dLinkedLibrary/prompts/2026-12-14-prompt-TOOL-dLinkedLibrary-113-spec-brief.md`,
  closing finding 1 of
  `memory/builds/dLinkedLibrary/reviews/2026-12-14-review-TOOL-dLinkedLibrary-1-closing-diff-round2.md`.

## 10. Reuse audit

No existing seam fits a commit-time compare of this pair as it stands: the only compare is the held
arm, `kit-dogfood-parity.PAIRS` is the memory-tree kit's Markdown render pairs, and no `precommit`
row reads `tools/codebase-map/`. The seam extended is `tools/codebase-map/check_gate_coverage.py#main`,
the one checker of the installed gate against the engine, with its leg's existing gov guard and the
manifest's `precommit`
key (`tools/run-gates/precommit.py#run_precommit`); the fixture driver is
`tools/codebase-map/selftest.py#_run_gate_coverage`. `python tools/codebase-map/house_index.py`, run at
`0305f1b7e`, offered `kit-dogfood-parity.PAIRS` as the seam for shipping kit documents into an
adopter's tree; section 4 rejects it for this pair. The R2 classification was a `tomllib` read of
every kit's `kit.toml` `[[files]]` rules over `git ls-files` filtered to `*.template.*` names, run at
`0305f1b7e`, which differs from `3ebf5bc67` only by records. The recall query below had printed
nothing after several minutes at `0305f1b7e`, so the review records and the code were read by hand;
a regrounding pass re-runs it.

Recall terms used: `python tools/memory-recall/query.py "where is the installed codebase-map gate compared with its template at commit time" --terms "gate template byte-identical check_gate_coverage precommit leg selftest held codebase-map adopter frozen-gate-vs-moving-engine"`
