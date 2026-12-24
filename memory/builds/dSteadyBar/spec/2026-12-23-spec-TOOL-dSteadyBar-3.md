# TOOL-dSteadyBar-3 — the evidence suite's GATE_CAUSE arm reads its leg's line, not the whole output file

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 3 · closes TOOL-dQuietDisk-52

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-3-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-3-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-3-deviation-4.md](../build/2026-12-23-build-TOOL-dSteadyBar-3-deviation-4.md) | deviation | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-prompt-TOOL-dSteadyBar-3-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-3-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-3-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-3-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-3-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-3-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

One arm of `tools/run-gates/run-gates.evidence.test.sh` compares a leg's whole output file with `0`.
The runner opens that file with a header line, so the arm has never passed. This unit makes the arm
read the one line its leg prints, so the suite is green and the arm grades the runner again.

## 2. Scope (IN)

- **S1** — The fixture leg `fx/cause.sh` prints one labelled line, `cause_seen <n>`, where `<n>` counts
  the `GATE_CAUSE=` entries in its own environment. Observed by AC1 and AC2.
- **S2** — The arm passes when the leg's output file holds the exact line `cause_seen 0`, and its
  failure text still prints the file. Observed by AC1 and AC2.
- **S3** — The suite is green on the daily held job at the default branch's tip, the accept line of
  TOOL-dQuietDisk-52. NOT OBSERVED by this unit: that job runs on the default branch, after the
  owner's landing.

## 3. Non-goals (OUT)

- `tools/run-gates/run-gates.sh`. The runner already unsets `GATE_CAUSE` before any leg starts, and
  its header line is wanted: other arms of the same suite pin it.
- The two `GATE_BASE_FROM` arms, which already read a labelled line and pass.
- A shared reader for a leg's own output. One arm needs the change, and `grep` on a labelled line is
  the suite's existing form.
- A run of the whole suite without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The held job's log of run 51049694464 at `dcfa9270` holds one failing line for this suite. The arm's
message prints the file it read:

```
FAIL — AC2 a leg inherited GATE_CAUSE, or the cause leg wrote no output: # run-gates | leg cause | exit 0
0
```

The leg answered `0`, which is the right answer. The arm strips whitespace from the whole file and
compares the result with `0` (`tools/run-gates/run-gates.evidence.test.sh@2b821615:901`), so the
header makes it fail.

| Fact | Where |
|---|---|
| The worker writes `# run-gates \| leg <name> \| exit <rc>` above the leg's output, in the run record's copy | `tools/run-gates/run-gates.sh@f41a8522:4608` |
| The runner reads `GATE_CAUSE` once and unsets it before any leg | `tools/run-gates/run-gates.sh@f41a8522:2914` |
| The sibling arms' leg prints `base_from_seen <n>` and they grep for that line | `tools/run-gates/run-gates.evidence.test.sh@2b821615:997` |

The header is older than the arm. The arm landed in `b843687cce` on 2026-11-20, and the ask was filed
on 2026-11-23. The class is own code, and no trait of the runner host is involved.

It was reproduced on node d on 2026-12-23 by running the arm's block alone: the suite's `rec_*`
helpers, then the block that opens `TOOL-dWitnessedBar-25 AC1-AC5`. The unchanged block printed the
same failing line. With the two edits below the arm passed. With the edits and the fixture runner's
`unset GATE_CAUSE` replaced by `:`, the leg printed `cause_seen 1` and the arm failed.

### The change

The leg's body becomes the shape of its sibling, `fx/basefrom.sh`:

```bash
echo "cause_seen $(env | grep -c "^GATE_CAUSE=")"
```

The arm's test becomes `grep -q '^cause_seen 0$' "$tl_d/1.out"`. A missing file, a leg that printed
nothing and a leg that saw the variable all fail it. The comment above the block names the labelled
line and says why the file is not compared whole.

### Inventory

`cause_seen` is a word in a fixture's output. It is no identifier, so no naming cell grades it.

### What it does not check

The arm reads one leg of one run. It says nothing about a retry's or a re-run's environment, which
the runner builds from the same unset shell.

### Files touched (estimate)

- `tools/run-gates/run-gates.evidence.test.sh`
- `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-3-acceptance-ledger.md`, the unit's
  acceptance ledger: hygiene check 23 refuses the closing commit without it
- `memory/LIVE.md`, `memory/backlog/TOOL.md` and `memory/builds/dSteadyBar/README.md`, as the index
  generator renders them on the status flip

### Alternatives rejected

- **Drop the first line before comparing.** It ties the arm to the header's line count, and an empty
  leg output would compare an empty string rather than name a missing line.
- **Read the runner's private work copy, which has no header.** That directory is removed when the bar
  exits, so the arm could not read it.
- **Take the header out of the run record.** Other arms and the per-leg log pin that line.

## 5. Production-readiness checklist

- security — N/A — a test fixture changes, and no write path or input does.
- perf / scale — N/A — the arm runs the same fixture bar.
- error / empty / loading states — a missing or empty output file fails the arm.
- observability — the failure text prints the file, so a leg that saw the variable shows `cause_seen 1`.
- risks — a pattern that can never fail. AC2 observes it red on a staged break.
- testing — the arm itself, probed alone by a unit pass.
- migration — N/A — no stored shape changes.
- user docs — N/A — no page under `help/` describes a suite's arm.

## 6. Acceptance criteria

Both probes run an excerpt under a short folder in `%TEMP%`: the suite's `rec_repo`, `rec_run`,
`rec_legs` and `rec_dir` helpers, then the block from its `TOOL-dWitnessedBar-25` heading to the
`GATE_CAUSE` arm. The excerpt sets the variables those helpers read and leaves out the opt-in call.

- **AC1** — When the excerpt runs on the changed file, it prints
  `ok — AC2 a leg's own environment holds no GATE_CAUSE`, and `1.out` in the fixture's run record holds
  the line `cause_seen 0`.
  Red when: the arm compares the whole file, as it does at BASE.
- **AC2** — When the same excerpt runs with the fixture's copy of the runner keeping the variable,
  its `unset GATE_CAUSE` line replaced by `:`, the arm fails and its text prints `cause_seen 1`.
  Red when: the arm passes on a leg that saw `GATE_CAUSE`.

## 7. Gates

`run-gates evidence` · `recall floor` · `recall floor arms`

New arm: tools/run-gates/run-gates.evidence.test.sh · covers AC1 AC2 · the existing `GATE_CAUSE` arm, rewritten; its failing case is a fixture runner whose `unset GATE_CAUSE` is replaced by `:` · none

The suite is slow and held, so its run stays owed until the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the build's brief, item 3, and the held job's log.
- rev-2 · 2026-12-24 · §4 · §7 · §10 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-3-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-3-deviation-4` (additive): Files touched gains the acceptance ledger and
  the three index renders. §7 names the two legs those `memory/` paths trip. The recall query's figure in
  §10 gains a pin on its own line, unchanged. No scope item or criterion moves.

## 10. Reuse audit

The seam is the labelled line of the same suite's `fx/basefrom.sh` leg, read by the two
`GATE_BASE_FROM` arms. No reuse scout record exists for this build at the time of writing, and no
existing seam fits better: a search of `tools/` and `.githooks/` for readers of a run record's `.out`
file found no other arm that compares one whole with a leg's answer. The arms that compare whole files
write the header into the file they expect.
The recall query timed out on node d after 100 seconds (PINNED 2026-12-23), so its hits are not recorded.

Recall terms used: GATE_CAUSE run-gates.evidence RUNDIR .out logged header gate-logs base_from_seen verdict cause write_redacted
