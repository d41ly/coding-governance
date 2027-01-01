# TOOL-aHonedEdge-16 — the improvement step picks by the plain order

**Status:** CLOSED · rev-2 · 2026-12-28 · node a · Tier-1 · base a030d58b · streams tooling · order 11

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md](../build/2026-12-27-build-TOOL-aHonedEdge-1-agent-ledger.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 |
| [2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv](../build/2026-12-27-build-TOOL-aHonedEdge-1-role-metrics.tsv) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 |
| [2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md](../build/2026-12-28-build-TOOL-aHonedEdge-1-runlog-fcf03b53.md) | log | TOOL-aHonedEdge-1 TOOL-aHonedEdge-2 TOOL-aHonedEdge-3 TOOL-aHonedEdge-4 TOOL-aHonedEdge-7 TOOL-aHonedEdge-10 TOOL-aHonedEdge-11 TOOL-aHonedEdge-12 TOOL-aHonedEdge-13 TOOL-aHonedEdge-14 |
| [2026-12-28-build-TOOL-aHonedEdge-16-acceptance-ledger.md](../build/2026-12-28-build-TOOL-aHonedEdge-16-acceptance-ledger.md) | log | — |
| [2026-12-28-build-TOOL-aHonedEdge-16-deviation-29.md](../build/2026-12-28-build-TOOL-aHonedEdge-16-deviation-29.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-16-deviation-30.md](../build/2026-12-28-build-TOOL-aHonedEdge-16-deviation-30.md) | deviation | — |
| [2026-12-28-build-TOOL-aHonedEdge-16-deviation-31.md](../build/2026-12-28-build-TOOL-aHonedEdge-16-deviation-31.md) | deviation | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-16-1-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-16-2-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-16-3-prompt-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-3-prompt-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-16-4-spec-writer.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-4-spec-writer.md) | log | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-16-fold.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-fold.md) | research | — |
| [2026-12-28-prompt-TOOL-aHonedEdge-16-spec-brief.md](../prompts/2026-12-28-prompt-TOOL-aHonedEdge-16-spec-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The aimed look lost the trial of TOOL-aHonedEdge-4, under the rule that
`memory/builds/aHonedEdge/prompts/2026-12-28-prompt-TOOL-aHonedEdge-4-regrade-brief.md` set before the verdicts. So the
improvement step looks at the files that changed most often, and it measures nothing before that look.

## 2. Scope (IN)

- **S1** — `run_open` picks with the order `plain`. The record holds the plain table, the improver gets the task text for
  that order, and no command of a picked file runs. Observed by AC1 and AC2.
- **S2** — `plain` is the default of `measure_range` and of `--order`. `--order aimed` prints what it prints today.
  Observed by AC3 and AC4.
- **S3** — The budget of `open` goes: the parameter of `run_open`, the option `--budget` of that verb, and its declared
  usage. The task's sentence on its figures goes too. Observed by AC5.
  **Readers:** by name: `tools/improve/improve.py`, `tools/improve/selftest.py`, `tools/improve/README.md`,
  `help/improve.md` and `tools/govkit/usage.toml`. by value: the usage stamp of `open` in `help/improve.md`.
- **S4** — The two module heads, the kit's README and the help page say what the step and the default do now, and name the
  trial's result in one sentence. Observed by AC6.
- **S5** — The self-test asks for the order it means, and has arms for S1 and S2. Observed by AC1, AC3 and AC4.

## 3. Non-goals (OUT)

- `tools/improve/prove.py` and every rule of the proof.
- A policy key, a flag or an environment variable that chooses the step's order.
- The removal of `--order aimed`, of its readings, of `LIMITS`, or of the `aimed` text in `INSERTS`.
- `--budget` of `measure.py` and the `budget` parameter of `measure_range`. The aimed order reads both.
- The trial's own script. It names both orders itself and is a record.
- A repair of the pick. TOOL-aHonedEdge-9 holds that ask.
- An edit of another spec, or of the build README's prose.

## 4. Design

BEFORE is the kit at `60e72ad3bb`. Each reading below was taken by a probe on 2026-12-28, in a scratch copy of the kit that
holds the code changes of this section.

### The step

`run_open(repo, slug, base, work)` calls `measure.measure_range(top, *ends, "plain", str(work))`. It names the order and
does not lean on the default, so a later change of the command's default does not move the step.

Nothing else is needed for the record and the task. `render_table` prints the order's name on its first line, and
`render_task` takes its last passage from `INSERTS` by the order in the result. The plain passage tells the improver to take
no measurement.

**The budget goes.** `measure_range` uses the budget to stop the runs of commands, and the plain order starts none. Over the
planted range `limits`, `measure.py` prints the same bytes with `--budget 0` and without it. An option that changes nothing
would only mislead, so `open` refuses `--budget` as an unknown argument.

**One sentence of the task goes.** `run_open` writes `Each figure below is PINNED ...` in front of the task. It was there
for the table of the aimed order. The plain task holds no reading, only the limits of the session. The record keeps its own
mark, since it shows touches.

**What stays.** `INSERTS["aimed"]` and the table in `render_task` have a reader outside the step: the trial's script renders
an aimed task with them, and the README lists `render_task` as a name other tools may import.

The help text of the verb `open` reads `pick the files, make the clone and write the unit's spec and task`.

### The command

`measure_range` gets `order="plain"`, and `--order` gets `default="plain"`. `ORDERS` keeps its two names and their sequence.
The help of `--budget` says that only the runs of `--order aimed` draw on it. No other caller leans on the default: the
trial's script names its order, and the self-test is below.

### The self-test

| Place | Change |
|---|---|
| `run_range` | takes `order="aimed"` and hands it on, so each arm on a reading keeps its meaning, `check_range_breaks` included |
| `run_step`, `check_refusals` | hand `run_open` no budget |
| `run_step` | replaces `prove.measure_command` around every open and hands back the calls as `measured` |
| `check_rules` | its direct call of `measure_range` names no order and no budget, and also expects `order` to be `plain` |
| `check_openings` | the expected pick is `check_more.py`, `check_rows.py`, `list.py`; the direct call of `measure_range` names `aimed` |
| `check_openings` | the new arm for S1, below, which reads those calls |
| `check_range_command` | the two readings that are compared byte for byte name `--order aimed`; the new arm for S2 stands beside them |

**The arm for S1** stands in two functions. `run_step` replaces `prove.measure_command` around every open by a stand-in that
raises `prove.Refused`, and hands back the calls as `measured`. `check_openings` reads them and expects four things: the
stand-in was never called, the record holds ` · plain · `, the task holds `do not time, profile or count`, and the task
holds no `measure: `. The stand-in raises `Refused`, which `measure_files` catches, so a break gives
failed assertions and does not end the suite. With the old order in `run_open` all four fail, by probe.

**The arm for S2** runs `measure.py` over the range `limits` with no order and with `--order plain`. The two outputs are
equal, and the first line holds ` · plain · `.

### What the pages say

Both `tools/improve/README.md` and `help/improve.md` say:

- `measure.py` ranks by how often a file changed in thirty days, and starts no command. That is the default.
- `--order aimed` asks for the readings and the limits. Only it runs the range's code, and only it draws on `--budget`.
- One trial compared the two orders, with two looks at each of three builds. The measurements did not pay for themselves
  there, and the result turned on how two commits were counted, so it is thin evidence. This is one sentence on each page,
  and it holds no figure of the result.
- The plain order can pick a file whose command fails or does not repeat itself, since it runs nothing. No commit to such a
  file is proven by that command.
- `open` picks from the build's own commits by the plain order.

In the README this touches the two usage lines, "How a range is measured", step 2 of "How a build's improvement step runs"
and the row of `measure.measure_range`, which names the default. In the help page it touches "Find where to look", whose
second example becomes `--order aimed --budget 0 --json`, the list entry of `--order`, and the entry of `open`. The heads of
`measure.py` and `improve.py` change in the same sense.

`tools/govkit/usage.toml` drops `"--budget="` from the row of `open`. The stamp of that row in `help/improve.md` becomes
`773f0ab0`, DERIVED from the row by `derive_usage_fingerprint` of `tools/govkit/docs_leg.py`. The row of `measure.py` keeps
its flags, so its stamp stays.

The kit's entry in `WIRE-INTO-PROJECT.md` says that `measure.py` starts a command only under `--order aimed`.

### Migration

The kit is not on the default branch yet, so no caller of `open --budget` exists outside this build, and the kit's version
stays. A record that an earlier `open` wrote is read as before.

### Files touched (estimate)

`tools/improve/improve.py` · `tools/improve/measure.py` · `tools/improve/selftest.py` · `tools/improve/README.md` ·
`help/improve.md` · `tools/govkit/usage.toml` · `WIRE-INTO-PROJECT.md`

### Bug classes

- `retirement-inventory-misses-readers-by-value` — the option of `open` is also spelled in the usage row and in a stamp
- `fixture-passes-by-finding-nothing` — an arm that ran under the new default would test no reading, so `run_range` names
  `aimed`
- `one-raising-case-ends-the-whole-run` — a stand-in that raises any other error would end the suite at the first break
- `amendment-leaves-its-other-half-standing` — four texts describe the old default beside the code

### Alternatives rejected

- `run_open` without an order, on the default alone. The step's choice would then hang on a default that a person's command
  owns, and the arm for S1 would watch that default and not the step.
- The option kept and ignored, or refused with a message of its own. Nobody has it yet, so there is nobody to tell.
- The aimed order deleted. The trial turned on how two commits were counted, which is no ground for that.

## 5. Acceptance criteria

The builder observes AC1, AC3 and AC4 from `tools/improve` by `python -B -c "import selftest; ..."` and direct calls of the
functions named. BEFORE for AC4 is `git archive 60e72ad3bb tools/improve`, unpacked in the scratch directory.

- **AC1** — When `run_step("open")` runs with `prove.measure_command` replaced by a stand-in that raises `prove.Refused`, the
  stand-in is not called. The record's table line holds ` · plain · ` and picks `check_more.py`, `check_rows.py` and
  `list.py`. The task holds `do not time, profile or count` and no `measure: `.
  Red when: `run_open` hands `measure_range` the value `aimed`. The builder sees the arm red with that value put back.
- **AC2** — When `git grep -n "Each figure below" -- tools/improve` runs, it prints nothing, and the task that AC1 wrote opens
  its text with `Work in the clone at`.
  Red when: the task pins readings that it does not hold.
- **AC3** — When `measure.py` runs over the range `limits` of `build_fixture()` with no `--order`, its output equals that of
  `--order plain`, and the first line holds ` · plain · `. `measure.measure_range(repo, base, head)["order"]` is `plain`.
  Red when: one of the two defaults still reads `aimed`.
- **AC4** — When `measure.py --order aimed` of the new code and `measure.py` of BEFORE, with no order, run over that same
  range, their outputs are equal, as text and under `--json`. `check_rules`, `check_ranges`, `check_range_breaks`,
  `check_range_command`, `check_places`, `check_openings` and `check_refusals`, each called with a function that prints what
  does not hold, print nothing.
  Red when: the aimed order changed, or an arm on a reading now runs under the plain order.
- **AC5** — When `python tools/improve/improve.py open tOne --budget 0` runs, it exits 2 with `unrecognized arguments`.
  `git grep -n "budget" -- tools/improve/improve.py` prints only the line `not graded: the budget was spent`. The row of
  `open` in `tools/govkit/usage.toml` holds no `--budget=`, and `derive_usage_fingerprint` of that row, with `tools` for its
  prefix, is the stamp in `help/improve.md`.
  Red when: a part of the option stays behind, or the page carries the old stamp.
- **AC6** — When a reader opens `tools/improve/README.md`, `help/improve.md` and the heads of `measure.py` and `improve.py`,
  each calls `plain` the default or the step's order, and none says that the step measures. Each page names the trial in one
  sentence with its three builds, its two looks and the two commits its result turned on. `git grep -n "default is .aimed" -- help tools/improve`
  prints nothing.
  Red when: a page still sends a reader to the old default, or states the trial's result as firm.

## 6. Gates

`improve selftest` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `writing practice (records and units)` · `docs` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix`

The close runs these. The leg `improve selftest` waits for the owner's typed opt-in, so each arm is observed RED and then
GREEN by a direct call. The step runs fewer commands than before and the new arms add two short runs, so the suite's budget
row stays.

New arm: tools/improve/selftest.py · covers AC1 · `run_open` with the value `aimed` put back · none
New arm: tools/improve/selftest.py · covers AC3 · each of the two defaults put back to `aimed` · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-28 · initial draft. Recall terms used: aimed plain order pick measure_range run_open budget improver
  render_task trial touches kept.
- rev-2 · 2026-12-28 · §4 §5 · folds `2026-12-28-build-TOOL-aHonedEdge-16-deviation-29`,
  `2026-12-28-build-TOOL-aHonedEdge-16-deviation-30` and `2026-12-28-build-TOOL-aHonedEdge-16-deviation-31`. The call with no
  order stands in `check_rules`, the stand-in stands in `run_step`, and the runbook is a touched file.
