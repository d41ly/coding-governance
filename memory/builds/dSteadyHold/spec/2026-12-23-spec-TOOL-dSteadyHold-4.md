# TOOL-dSteadyHold-4 — the spec-tokens self-test green: paths handed between bash and python are native, and the PG1 arms exit 0

**Status:** CLOSED · rev-3 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-dTrueNorth-103

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-4-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-4-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-4-deviation-13.md](../build/2026-12-23-build-TOOL-dSteadyHold-4-deviation-13.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-4-deviation-14.md](../build/2026-12-23-build-TOOL-dSteadyHold-4-deviation-14.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-4-deviation-15.md](../build/2026-12-23-build-TOOL-dSteadyHold-4-deviation-15.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-4-widen-2.md](../build/2026-12-23-build-TOOL-dSteadyHold-4-widen-2.md) | widen | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-4-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-4-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-4-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-4-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-4-3-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-4-3-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-4-4-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-4-4-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-4-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-4-fold.md) | research | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-4-revision.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-4-revision.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-1 TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds four arms of the spec-tokens self-test at dcfa9270. Two are
packet-scope arms and two are PG1 cache steps, and in each the checker exits 1 over a fixture where the
arm wants 0. The held step runs the suite under an MSYS-form `TMPDIR`, which a developer's shell need
not set. This unit finds each exit's cause by a direct run and fixes it, in the suite or the checker.

## 2. Scope (IN)

The held-step log is `held_spec-tokens_self-test.txt` under the build's scratch `jobs/` folder, read at
writing time. It prints each arm's exit code and never the checker's hit rows, so the cause is not in it.

- **S1** — The two fixtures are rebuilt by their own lines of `tools/check-spec-tokens.test.sh` under an
  MSYS-form `TMPDIR`, the class of the held step's `/tmp/...`, spelled as AC1 spells it, and the checker's
  hit rows are read for each failing run. The failing runs are the `scope` fixture under
  `SPEC_TOKENS_PACKETS_OF=tOne` and the `pgrade` fixture's `seed` and `rerun` steps. The rows found are
  quoted in the unit's acceptance ledger. Observed by AC1.
- **S2** — Every path the suite hands python spells the native form, `cygpath -m` where `cygpath`
  resolves: as an argument, as an environment value, and inside a file python reads. A path python
  receives in MSYS form, in a file or an argument the shell does not convert, is the class this
  closes. Observed by AC2.
- **S3** — Each of the four arms reads exit 0 where it wants 0, by S2 or by the fix S1's rows name:
  `dLightToll-5 AC2 a scope naming a build with no packet checks none and says so`, `dLightToll-5 AC3
  a waiver row for a live packet the scope left unchecked is not stale`, and the `PG1 seed` and `PG1
  rerun` steps. A row that only the runner's environment raises is classed with its log line, and the
  arm is not waived. Observed by AC3.
- **S4** — The `sc_runs` read in `run_packet_checker` stops printing `No such file or directory` for
  an absent `runs` file. Its `2>/dev/null` sits after the `<` it is meant to silence, and redirections
  apply in order. Observed by AC4.

## 3. Non-goals (OUT)

- The 300 arms the log prints `arm ok`, a count PINNED to that log, and its skip lines for legs under
  the 300 s bound, declared at tools/check-spec-tokens.test.sh@e72c8f2346e9:1257, which are the suite's
  design.
- The checker's joins and their grammar, beyond the defect S1's rows name.

### Edges

none

## 4. Design

The held step in `.github/workflows/remote-ci.yml@66d4b6a07059` runs `TMPDIR="$scratch" timeout ...
bash -c "$argv"`, and `$scratch` comes from `mktemp -d` under Git Bash. So `base=$(mktemp -d)` in the
suite is `/tmp/tmp.<x>/tmp.<y>`, an MSYS path. Git Bash converts such a path in an argument or an
environment value it hands a native program, and never inside a file the program reads. The log shows
the form: `/tmp/tmp.2C1hghOsKT/tmp.6ysiCjtdYq/scope/.git/pk/runs`. A suite whose temp root is native
from its first line hands python one spelling everywhere, whatever the caller's `TMPDIR`.

S2 converts `base` once, beside its `mktemp -d`, where `cygpath` resolves; every path built from it
inherits the native form. `skills/session-kickoff/manifest-check.test.sh` does the same with its
`TMP`, by `cygpath -m`. A path the suite puts on `PATH`, if any, keeps the POSIX form, because a drive
colon splits a `PATH` entry; `TOOL-dSteadyHold-8` meets that class in the manifest-check suite.

S1 comes first because the log names no cause. Its rows are the same, with the same exit 1, under an
MSYS `TMPDIR` and under a native one, so no path's spelling reds the four arms and no join of the checker
is at fault. The cause is two fixture defects, and each is S3's fix, in the suite:

- The overlay arms, SD5 and SD8, wrote their red spec, a `TOOL-tOne-7` naming an imaginary leg, into the
  `scope` repository the packet arms reuse. They now build a repository of their own, `specmode`.
- The `pgrade` fixture's waiver rows were in a grammar the ledger factory refuses. They are rewritten as
  ledger rows, one per seeded hit, each going stale after its own step.

S2 fixes no red of the four. It lands as the class fix, for a path python reads inside a file.

### Files touched (estimate)

- `tools/check-spec-tokens.test.sh`; the checker, `tools/check-spec-tokens.py`, is untouched
- `memory/builds/dSteadyHold/build/2026-12-23-build-TOOL-dSteadyHold-4-1-acceptance-ledger.md`, the
  acceptance-ledger log record S1 and AC1 quote the hit rows in, and memory-hygiene check 23 requires of
  a CLOSED unit
- the generated index files the commit hooks render: `memory/LIVE.md`, `memory/backlog/TOOL.md` and
  `memory/builds/dSteadyHold/README.md`

### Alternatives rejected

- Converting each path at each use. The next arm written against `base` would reopen the class.

## 5. Production-readiness checklist

- security — N/A: fixtures in temporary repositories; no write path or surface moves.
- perf / scale — N/A: one `cygpath` call per suite run.
- error / empty / loading states — where `cygpath` does not resolve, `base` keeps its form, as on Linux.
- observability — S1's rows are quoted in the acceptance ledger, so the class is on record.
- risks — a native `base` on a `PATH` entry; S2 keeps any such entry POSIX.
- testing — AC1 to AC4 are direct runs over the suite's own fixtures; the suite is the owner's opt-in.
- migration — N/A: no stored shape changes.
- user docs — N/A: no adopter-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When the `scope` and `pgrade` fixtures are built under `TMPDIR=/d/tmp/sh4` and
  `check-spec-tokens.py` runs over each as the failing arms run it, the acceptance ledger quotes its
  hit rows. That spelling is an MSYS-form path inside a sanctioned scratch root: `scratch-guard.js`
  refuses an agent's command whose temp root is `/tmp`. The held runner's own `/tmp` form is observed
  only by the next daily held job.
  Red when: the rows are not read and the cause is assumed.
- **AC2** — When `grep -n 'mktemp -d' tools/check-spec-tokens.test.sh` is read, the line setting
  `base` is followed by its `cygpath -m` conversion.
  Red when: `base` keeps the MSYS form under Git Bash.
- **AC3** — When the `scope` fixture runs under `SPEC_TOKENS_PACKETS_OF=tOne`, and the `pgrade`
  fixture's `seed` step runs, each under an MSYS-form `TMPDIR`, `check-spec-tokens.py` exits 0.
  Red when: the cause S1 names is left in place.
- **AC4** — When `run_packet_checker` runs over a tree with no `.git/pk/runs`, its output holds no
  `No such file or directory` line.
  Red when: the `2>/dev/null` stays after the `<`.

## 7. Gates

`spec-tokens self-test` · `memory hygiene` · `lexicon naming predicates` · `recall floor` · `recall floor arms`

The close runs the bar once. The records in §4's files touched trip the guards of the last two legs. The
spec-tokens self-test is a held suite: it runs only on the owner's typed `slow suites:`, and until then it
is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · section 3's suite bound pinned on its line to the suite line declaring it,
  per 2026-12-23-prompt-TOOL-dSteadyHold-4-revision; no criterion changes.
- rev-3 · 2026-12-23 · §2 · §4 · §6 · §7 · the fold of `2026-12-23-prompt-TOOL-dSteadyHold-4-fold`, folding
  `2026-12-23-build-TOOL-dSteadyHold-4-deviation-13` (§4: the cause is two fixture defects, not a path's
  spelling), `2026-12-23-build-TOOL-dSteadyHold-4-deviation-14` (AC1, and S1 with it: the direct runs
  spell `TMPDIR` `/d/tmp/sh4`) and `2026-12-23-build-TOOL-dSteadyHold-4-deviation-15` (§4: the acceptance
  ledger and the generated index files join Files touched, and the checker is untouched). §7 names the two
  recall-floor legs those paths trip.

## 10. Reuse audit

The seam is the suite's own temp root, `base`, converted once, as `manifest-check.test.sh` converts its
`TMP`. Beyond it, no existing seam fits: no shared shell helper in `tools/lib/` derives a native temp
root for a suite.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
