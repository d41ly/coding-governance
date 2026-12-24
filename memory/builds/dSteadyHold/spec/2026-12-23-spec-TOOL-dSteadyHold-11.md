# TOOL-dSteadyHold-11 — the closing review's nine medium and low items closed, batched

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling+kickoff

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |
| [2026-12-23-build-TOOL-dSteadyHold-11-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-11-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-11-deviation-45.md](../build/2026-12-23-build-TOOL-dSteadyHold-11-deviation-45.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-11-widen-7.md](../build/2026-12-23-build-TOOL-dSteadyHold-11-widen-7.md) | widen | — |
| [2026-12-23-build-TOOL-dSteadyHold-11-widen-8.md](../build/2026-12-23-build-TOOL-dSteadyHold-11-widen-8.md) | widen | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-11-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-11-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-11-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-11-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-11-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-11-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-11-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-11-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-11-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-11-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-11-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-11-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The closing diff review confirmed nine items over this build's ten units, five medium and four low. Four
are behaviour: the card append grades less than it did, two readers disagree on a key, a damaged ref
reads as no commit, and a refusal speaks for lines it skipped. One is shipped text a unit made false, and
four are gaps in a guard or in the arms. This unit closes all nine, so the ten units land with no
confirmed finding open.

## 2. Scope (IN)

The review is `memory/builds/dSteadyHold/reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md`.
Each item below is one of its items, in its order. S1 lands first, because S8 and S9 rest on where it
puts the exemption; the others are independent.

- **S1** — M1. The exemption for the cells whose inputs sit outside the tree applies to the stored card's
  startup part alone, inside `check_card`. `extract_card_tokens` grades every line it is handed, so
  `--card --append` annotates an untrue citation on any typed line. The help page says so. Observed by AC1.
- **S2** — M2. `WIRE-INTO-PROJECT.md`, `tools/unattended/ASKS.template.md` and
  `tools/unattended/VERBS.template.md` state the rule `gen_build_index.py` holds, in the words §4 gives.
  The two guides copied from those templates follow them. Observed by AC2.
- **S3** — M3. The guard of the `drift-audit selftest` leg covers every module the gate-health fixture
  copies, declared in `tools/govkit/registry.toml` and rendered into `tools/gate-legs.json`. An arm reds
  when a module of that closure sits outside the guard. Observed by AC3.
- **S4** — M4. An arm plants an unparsable module in a copy of the two kits and wants the gate-health
  fixture's named refusal, once for each way the refusal finds the module's name. Observed by AC4.
- **S5** — M5. An arm renders a wall that no public time difference holds and wants `check_record_times`
  to name it. Observed by AC5.
- **S6** — L1. One function says what key a front-matter line carries. `parse_front_matter` and
  `remove_front_matter_status` both read it, and the second refuses where it finds no line to take out.
  Observed by AC6.
- **S7** — L2. `check_head_born` answers False only for an unborn HEAD, so a damaged branch ref meets the
  policy reader's own refusal. Observed by AC7.
- **S8** — L3. The `DEAD PROBE` refusal of `--card --check` says how many lines went ungraded and which
  cells they belong to. Observed by AC8.
- **S9** — L4. An arm exercises each of the five words of `CARD_OUTSIDE_CELLS`. Observed by AC9.

## 3. Non-goals (OUT)

- The review's three refuted findings: 8, 11 and 14.
- Any other change to the ten units' behaviour. A clean `--card --check` still prints nothing, and the
  five startup cells stay ungraded there.
- A new leg. Every arm joins a suite that runs today.
- The `ids:` line's own match in `apply_front_matter_ids`. It refuses by name where it finds no line, so
  it never passes silently.
- A gate comparing prose with a generator's rule. The review keeps that as a documented check.
- The held suites' own runs, which need the owner's typed opt-in.

### Edges

none

## 4. Design

Code is cited as read at 02478d2e, whose product files are those the review graded.

### The card check: S1, S8 and S9

`extract_card_tokens` (`skills/session-kickoff/manifest-check.sh#extract_card_tokens`) blanks the exempt
lines and writes their count to `$CARD_TMP/outside`. Three callers reach it through
`check_card_citations`: the append, the stored-card check, and the route re-check of `derive_resume_lines`.
Only the second was meant to be exempt.

The blanking and the count move to the awk in `check_card` that already blanks the `recent —` run. It
gains one state: the tail opens at the first line after that run, which is the rule `CARD_PARTS_AWK`
holds. A line before the tail whose first word is in `CARD_OUTSIDE_CELLS` and whose second is the dash is
blanked and counted. Every cell renders above `recent —`, so each is in the startup part. The `## `
heading test goes away, since no typed line is in that part.

`extract_card_tokens` keeps blanking the `UNVERIFIED —` annotation lines, and nothing else. The route
re-check then reads the startup cells' tokens again, as it did at e0f261ed. It discards
citation misses, and the review judged that it loses nothing.

For S8, the zero-token branch of `check_card` reads the count. Above zero, the refusal says the card
carries no such token on a line the check grades. It then gives the count and the words of
`CARD_OUTSIDE_CELLS`, in the form the failing check's `not graded —` line uses. At zero it reads as today.
The exit stays 1.

The arms sit beside the `K2 AC2` and `K2 AC6` checks and store their cards through `write_card_view`. S1's
body opens `memory — nope/preamble.md` and reads the annotation under that row. S9 plants
`<word> — nope/<word>.md` for each word directly above `recent —`, and `live — nope/live.md` as the control.
S8 tightens the `K2 S7` check, whose card names no path but the health log its `health —` line says is
absent.

Four comments state the old place of the rule and move with it: above `CARD_OUTSIDE_CELLS`, above
`extract_card_tokens`, above `check_card`, and above the `K2 AC2` arm. `help/orientation-card.md` says
that a typed line is graded whatever word it opens with, above the body's first heading and below it, and
that the `DEAD PROBE` refusal counts the ungraded lines.

### The status rule in shipped text: S2

The generator removes the scaffold's line under `--write`, reports it as drift under `--check`, and
refuses any other value beside a parseable spec header
(`tools/memory-tree/gen_build_index.py#derive_status`). The three texts say this, wrapped to each file's
width:

- `WIRE-INTO-PROJECT.md`, step 3 of the index migration, in place of the `HARD ERROR` clause: "Once one
  does, `gen_build_index.py --write` takes the scaffold's `status: OPEN` out, and `--check` names the
  README as drift until it has. Any other `status:` value beside such a spec is refused, because that is
  two answers to one question."
- `ASKS.template.md`, the whole paragraph: "**The scaffold's `status: OPEN` ends with the build's first
  spec header.** The generator needs an authored status while no spec exists to derive one from. Once a
  spec carries a parseable header, `gen_build_index.py --write` takes that line out, and `--check` names
  the README as drift until it has. No hand edit is owed. Any other authored value beside a spec header is
  refused, as two answers to one question."
- `VERBS.template.md`, the last sentence of the `asks:` step: "The build's first spec commit carries the
  README as `gen_build_index.py --write` renders it, without the scaffold's `status: OPEN` (§1)."

`bash tools/unattended/adopt-unattended.sh` copies the two templates to `memory/guides/UNATTENDED-ASKS.md`
and `memory/guides/UNATTENDED-VERBS.md`. Neither carries a placeholder.

### The gate-health fixture: S3 and S4

The guard names six memory-tree files, and the closure `import_walk.derive_module_closure` returns for
`build_records.py` holds modules outside them. In the registry row, `{prefix}/memory-tree/` replaces those
six entries. The other entries stay. `python tools/run-gates/leg_factory.py --write` renders the manifest
from the row, so neither file is typed twice, and the `gate-leg conformance` leg already compares them.

One arm beside `test_gate_health` in `tools/drift-audit/selftest.py` derives that closure from the
memory-tree kit `resolve_kit_dir` finds. It reads the leg's guard from the `gate-legs.json` above the
kit. It wants the leg present, `build_records.py` and `import_walk.py` in the closure, and no closure
module outside every guard entry. An entry ending in `/` covers what sits under it, and any other covers
itself. The first two wants keep an empty population from passing.

A second arm copies the two kits to a scratch folder and plants a break in the copy's `record_causes.py`.
It then runs the copy's `drift_report.py --gate-health --fixture held --selection <empty>`. The plant is
`def (` first, whose error carries a filename, then a null byte, whose error carries none and so reaches
the search by bytes. Each wants exit 2, `record_causes.py does not parse` on stderr and no `Traceback`.

### The wall clause: S5

`render_staged` in `tools/runlog/selftest.py` gains `wall=None`. Given a value, the act row carries it in
place of the record window's span. `test_record_time_population` gains a RED beside RED 1 that renders
`9h59m`. It first wants the token in both copies of `read_record_copies` and outside the rendered forms of
`fx["diffs"]`, as the arm's docstring requires of every break. Then it wants one line per copy naming the
token.

### One key rule: S6

`parse_front_matter_key(line)` returns the text before the first colon, stripped, which is what
`parse_front_matter` computes in place today. That function reads it, and `remove_front_matter_status`
compares it with `status`. So `status : OPEN` is one key to both.

`remove_front_matter_status` takes the README's path as `apply_front_matter_ids` does. It raises a
`Problem` naming that path where the walk ends with no such line. `plan` calls it only for a build
`collect` flagged, so reaching that refusal means the two readers disagree again.

### The unborn HEAD: S7

`git rev-parse --verify --quiet HEAD` exits 1 for an unborn HEAD and for a garbage or empty branch ref
alike. `legacy_ledger.read_head_sha` in the same kit already tells them apart. It answers `NULL_SHA` only
where HEAD names a branch that `git for-each-ref` does not list and says nothing about on stderr.
`check_head_born` becomes a comparison of that answer with `NULL_SHA`.

Probed in scratch repositories at writing time, that comparison answers False for the unborn one. It
answers True for a garbage ref, an empty ref, a ref to a missing object and a damaged ref in a linked
worktree. `read_armed_views` then raises the policy reader's `ValueError` on each of those four. A HEAD
that names a commit still costs one git call.

### Inventory

| Name | Kind | Home |
|---|---|---|
| `parse_front_matter_key` | Python function | `gen_build_index.py` |
| `test_gate_health_guard` | Python function | the drift-audit `selftest.py` |
| `test_gate_health_unparsable` | Python function | the drift-audit `selftest.py` |

The cell that grades all three is the lexicon's Python functions cell.

### Files touched (estimate)

- `skills/session-kickoff/manifest-check.sh`
- `skills/session-kickoff/manifest-check.test.sh`
- `help/orientation-card.md`
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, owed because the checker and the leg
  manifest are both on its `watch:` line
- `WIRE-INTO-PROJECT.md`
- `tools/unattended/ASKS.template.md`
- `tools/unattended/VERBS.template.md`
- `memory/guides/UNATTENDED-ASKS.md`
- `memory/guides/UNATTENDED-VERBS.md`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json`, rendered
- `tools/drift-audit/selftest.py`
- `tools/runlog/selftest.py`
- `tools/memory-tree/gen_build_index.py`
- `tools/memory-tree/library_views.py`
- `memory/map/generated/symbols.json`, regenerated for the three new functions
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-11-1-acceptance-ledger.md`, the
  acceptance ledger a closed Tier-2 unit owes

A shell file that outgrows its row in the shell-role ledger is named in the builder's return, and the
main loop widens the row.

### Alternatives rejected

- Exiting 0 where every citation sat in an ungraded cell, the second form the review allows for L3. The
  check would then pass a card on which it graded nothing.
- Listing the closure's files in the guard. The list goes stale at the next import, and the directory
  entry is one many legs already carry.
- A second unborn test written in `library_views.py`. The kit holds one, with its limits stated.

## 5. Production-readiness checklist

- security — S1 restores the mark on untrue citations at the write door a session types through.
- perf / scale — S7 adds two git calls on an unborn or damaged HEAD alone. S3 runs a held leg on more
  edits, on an opted-in local run alone.
- error / empty / loading states — S6 and S7 turn two silent passes into named refusals.
- observability — S8's refusal says how many lines went ungraded, and in which cells.
- risks — `read_head_sha` reads an unborn branch beside refs nested under its name as no HEAD, a limit its
  docstring states. That tree meets the policy refusal rather than the off line.
- testing — AC1 to AC9 are direct probes. Each arm is seen red with its mechanism removed, one at a time,
  over a scratch copy.
- migration — N/A: no stored shape changes, and a card already stored is read by the next check.
- user docs — `help/orientation-card.md` for S1 and S8, `WIRE-INTO-PROJECT.md` and the two guides for S2.

## 6. Acceptance criteria

Each criterion carries its item's Where, Fix and Left-shift from the review. The `class` names are the
gotcha records' own.

- **AC1** — When a body goes through `manifest-check.sh --card --append` with a first line, above any
  heading, that opens `memory —` and names an untracked path, the append prints an `UNVERIFIED —` line for
  that path and its closing line counts 1 unverified. The next `--card --check` reports the same path, and
  nothing for the `health —` cell.
  Red when: `extract_card_tokens` blanks the exempt lines itself, as it does at 02478d2e.
  Where: `extract_card_tokens` in `skills/session-kickoff/manifest-check.sh`.
  Fix: exempt the stored card's startup part alone, in `check_card`, and move the count with it.
  Left-shift: an append arm in the `manifest-check self-test` leg; class
  `refinement-replaces-the-rule-it-refines`.
- **AC2** — When `git grep -nE "deleted by the build's first spec commit|refuses an authored status beside|does carry one is a HARD ERROR|commit deletes a scaffolded README" -- WIRE-INTO-PROJECT.md tools skills help memory/guides`
  runs, it prints nothing. When `cmp` compares each of the two templates with its guide, it finds no
  difference.
  Red when: any one of the five files keeps its old sentence, or a guide is not copied again.
  Where: `WIRE-INTO-PROJECT.md`, `tools/unattended/ASKS.template.md`, `tools/unattended/VERBS.template.md`
  and the two guides.
  Fix: state the rule the generator holds, then copy the templates out.
  Left-shift: a documented check, no gate: a unit that changes what a generator refuses greps every
  shipped document for the old refusal before it closes; class `amendment-leaves-its-other-half-standing`.
- **AC3** — When `test_gate_health_guard` runs alone, it passes, and the join of
  `import_walk.derive_module_closure` over `build_records.py` with the leg's guard leaves no module
  uncovered. When `leg_factory.py --check` runs, it exits 0.
  Red when: the six file entries stand in for `{prefix}/memory-tree/` again.
  Where: the `drift-audit selftest` row of `tools/govkit/registry.toml` and of `tools/gate-legs.json`.
  Fix: widen the guard to the kit's directory in both files, and read zero uncovered.
  Left-shift: a check that the closure is a subset of the leg's guard; class
  `held-suite-guard-misses-a-sibling-kit`.
- **AC4** — When `drift_report.py --gate-health --fixture held --selection <empty>` runs in a copy of the
  two kits whose `record_causes.py` holds `def (`, it exits 2 with `record_causes.py does not parse` on
  stderr and no `Traceback`. A null byte in place of `def (` reads the same.
  Red when: the `except (SyntaxError, ValueError)` branch is removed; for the null byte alone, when the
  search by bytes is.
  Where: `run_gate_health_fixture` in `tools/drift-audit/drift_report.py`, for an arm beside
  `test_gate_health`.
  Fix: the arm §4 states, with both plants.
  Left-shift: the arm runs in the `drift-audit selftest` leg; class
  `observed-by-claim-no-arm-discharges`.
- **AC5** — When `render_staged(m, commitment, wall="9h59m")` renders, `check_record_times` returns a line
  naming `9h59m` for the markdown copy and one for the twin.
  Red when: the wall clause of `check_record_times` is removed, or its set admits any token.
  Where: `check_record_times` and `render_staged` in the runlog suite.
  Fix: the `wall` parameter and a RED beside RED 1, which first proves its token reached both copies and
  is no public difference.
  Left-shift: the arm runs in the `runlog selftest` leg. The main loop sweeps the build's other acceptance
  ledgers for a staged red no shipped arm repeats, and files each it finds; class
  `observed-by-claim-no-arm-discharges`.
- **AC6** — When `gen_build_index.py --write` runs over a build with a staged spec and a README whose key
  reads `status : OPEN`, it exits 0 and the README holds no line whose key is `status`. When
  `remove_front_matter_status` is called on front matter with no such line, it raises a `Problem` naming
  the README.
  Red when: the remover matches on `status:` at the line's start; for the second half, when it returns the
  text unchanged.
  Where: `remove_front_matter_status` in `tools/memory-tree/gen_build_index.py`.
  Fix: match the key as the parser does, and refuse where a flagged build has no line to take out.
  Left-shift: an arm with `status : OPEN` in the `build-index selftest` leg; class
  `two-answers-to-one-question`.
- **AC7** — When `library_views.check_head_born` reads a repository whose current branch ref holds
  garbage, it returns True, and `read_armed_views` there raises the policy reader's `ValueError`. Over a
  repository with no commit it returns False.
  Red when: any exit 1 of `git rev-parse` reads as unborn, as at 02478d2e.
  Where: `check_head_born` in `tools/memory-tree/library_views.py`.
  Fix: confirm the unborn state through git before answering False, so a linked worktree resolves too.
  Left-shift: a plant with a garbage ref file beside an unborn one in the `build-index selftest` leg;
  class `swallowed-delegate-reads-as-clean`.
- **AC8** — When `manifest-check.sh --card --check` runs over a card whose only path is the health log its
  `health — none recorded` line names, it exits 1. Its `DEAD PROBE` line gives the count of ungraded lines
  and the five cell words.
  Red when: the zero-token branch does not read the count.
  Where: the zero-token branch of `check_card` in `skills/session-kickoff/manifest-check.sh`.
  Fix: name the ungraded lines and the `CARD_OUTSIDE_CELLS` words in the message.
  Left-shift: an arm over such a card in the `manifest-check self-test` leg; class
  `refusal-message-prints-a-figure-its-check-does-not-compare`.
- **AC9** — When a stored card's startup part holds one planted line for each of `cli`, `worktrees`,
  `drift`, `memory` and `health`, each naming its own untracked path, and a sixth opening `live —`,
  `manifest-check.sh --card --check` prints one `UNVERIFIED —` line, for the sixth.
  Red when: any one of the five words is dropped from `CARD_OUTSIDE_CELLS`, each tried in turn.
  Where: `CARD_OUTSIDE_CELLS`, for an arm beside the `K2 AC6` checks of the manifest-check suite.
  Fix: plant one line per word in the startup part, and a graded sixth as the control.
  Left-shift: the arm runs in the `manifest-check self-test` leg; class `filter-term-no-fixture-reaches`.

## 7. Gates

`memory hygiene` · `lexicon naming predicates` · `gate-leg conformance` · `manifest-check self-test` · `build-index selftest` · `runlog selftest` · `drift-audit selftest` · `adopt instructions selftest` · `recall floor` · `recall floor arms` · `run-gates gov canary` · `run-gates canary` · `measure-legs selftest` · `govkit refusal join` · `govkit acceptance matrix` · `tier2-review self-test`

The close runs the bar once, `bash tools/run-gates/run-gates.sh`. The legs from `adopt instructions selftest`
on are owed by the guards §4's files touched trip. A held suite runs only on the owner's typed
`slow suites:`, and until then it is named owed. So each arm below is observed RED, then GREEN, by a direct
call of that arm over a scratch copy.

The three arms of the manifest-check suite add eleven rows to it. Its floor rises by those rows, from 508 to
519, PINNED at 0b8eff07 (`skills/session-kickoff/manifest-check.test.sh#FLOOR_ASSERTIONS`). Under an unraised
floor the arms could be deleted with the suite still green.

New arm: skills/session-kickoff/manifest-check.test.sh · covers AC1 · the exemption put back in `extract_card_tokens` · FLOOR_ASSERTIONS, by the six rows the arm adds
New arm: tools/drift-audit/selftest.py · covers AC3 · the six file entries put back in a scratch copy's manifest · CHECK_FLOOR, by the checks the arm adds
New arm: tools/drift-audit/selftest.py · covers AC4 · the `except (SyntaxError, ValueError)` branch removed, then the search by bytes alone · CHECK_FLOOR, by the checks the arm adds
New arm: tools/runlog/selftest.py · covers AC5 · the wall clause removed from `check_record_times` · ASSERTION_FLOOR, by the checks the arm adds
New arm: tools/memory-tree/gen_build_index.py · covers AC6 · the remover's match on `status:` restored, then its refusal removed · none
New arm: tools/memory-tree/gen_build_index.py · covers AC7 · the exit-1 reading of `git rev-parse` restored · none
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC8 · the count left out of the refusal · FLOOR_ASSERTIONS, by the two rows the arm adds
New arm: skills/session-kickoff/manifest-check.test.sh · covers AC9 · each word dropped from `CARD_OUTSIDE_CELLS`, one at a time · FLOOR_ASSERTIONS, by the three rows the arm adds

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the closing review's nine items and the code at 02478d2e.
- rev-2 · 2026-12-23 · §7 · the fold of `2026-12-23-prompt-TOOL-dSteadyHold-11-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-11-deviation-45` (the manifest-check suite's floor rises by the
  eleven rows its three arms add, and each of their `New arm:` lines names that floor).

## 10. Reuse audit

No scout record names this unit, so each seam below was read in the code.

- `check_card`'s own awk and the startup rule of `CARD_PARTS_AWK`, for S1 and S8.
- `legacy_ledger.read_head_sha`, for S7. `TOOL-dSteadyHold-2` §10 says no helper in the kit answers whether
  `HEAD` names a commit. This one does, and the kit's verdict epoch already lists its module.
- `import_walk.derive_module_closure` and `leg_factory.py --write`, for S3.
- `test_gate_health`, `render_staged` and the placed-build scaffold arm, for S4, S5 and S6.

For the wording of S2, no existing seam fits: no gate compares prose with a generator's rule.

Recall terms used: "which existing readers and arms close the dSteadyHold closing review's mediums and lows"
--terms "unborn HEAD read_head_sha legacy_ledger front-matter status key derive_module_closure leg guard closure CARD_OUTSIDE_CELLS UNVERIFIED append render_staged wall gate-health fixture"
