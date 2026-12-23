# TOOL-dSteadyHold-1 — the memory-hygiene self-test green: its arms match the kit's current conf keys, scaffold render and check 20

**Status:** CLOSED · rev-1 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-aBriskPreflight-15 TOOL-aPairedSlots-18 TOOL-aPrimedIndex-13

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-1.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-2.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-3.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-4.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-red-fix-1.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-widen-1.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-widen-1.md) | widen | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-1-brief.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds the memory-hygiene self-test at dcfa9270 and then kills it
at its 2442 s bound. This unit returns each red arm to green by fixing the kit or the arm, and classes
any red no fix moves as runner environment with the log line that shows it.

## 2. Scope (IN)

The held-step log is `held_memory-hygiene_self-test.txt` under the build's scratch `jobs/` folder,
read at writing time. Each item names the arm's own failure line from that log.

- **S1** — The two conf-key parity arms of `tools/memory-tree/check-memory-hygiene.test.sh` go green.
  The engine arm reports `WSL_DISTRO_NAME`. The module arm, `_pyparity`, reports `CLAUDECODE`,
  `CLAUDE_CODE_SESSION_ID`, `CODEOWNERS`, `COMPUTERNAME`, `FOREIGN_PREFIX_PROBE`, `GOV_DOOR_VERB`,
  `HEAD`, `HS_RESOLVED`, `MAP_ROOT`, `MEMO_PROBE`, `NPM_TOKEN`, `TEMP` and `WSL_DISTRO_NAME`. Each
  name is classed by reading its reader. A conf key this kit owns is declared in
  `tools/memory-tree/.memory-tree.conf.example`. An environment variable, a module constant or another
  kit's key joins `_engexempt` or `_pyexempt` with its reason line in the comment block above it, as
  each present member has. Observed by AC1.
- **S2** — The three check 20 arms read the lines `row_grammar.py --check` prints. Check 20 prints
  `check 20:` lines with no `HYGIENE check 20 FAILED` heading, and `chit` reads only under that
  heading, so each arm reports `did not report`. The arms read check 20's own lines, and the
  `exit=` arms stay as they are. Observed by AC2.
- **S3** — The scaffold arms go green once a tree with no commit renders: `a freshly scaffolded tree
  is not clean`, `adopt-memory-tree.sh --scaffold did not complete`, `a tree built by
  adopt-memory-tree.sh --scaffold is not hygiene-clean` and the seed-across `AC1` arm. All four trace
  to `library views refused · ... HEAD names no commit`, which `TOOL-dSteadyHold-2` removes. Any of the
  four still red after it is fixed here or classed. Observed by AC3.
- **S4** — The remaining named arms are reproduced by a direct run of the command each arm wraps, then
  fixed in their kit or classed: `--offenders let the default mode's prose through`, `unexpected:
  2026-08-01-build-ARCH-tFixture-1.md`, `missing exact line: exit=0`, `a green checks 17-19 run
  swallowed gotchas.py's NOT resolved line`, the two `did not key check 18's ungated record under
  17-19` arms, and the five build-records `missing:` arms of the `gov_record.py new` fixture. Observed
  by AC4.
- **S5** — The suite runs to its last arm inside its bound. The log ends after the arm `check 3 admits
  the kit registries` with `KILLED at its 2442s bound`. NOT OBSERVED by a pass criterion: only a whole
  run measures it, and that run is the owner's `slow suites:`. A kill there is classed by its last
  printed arm.

## 3. Non-goals (OUT)

- The `{prefix}` locator defect that grades held-red asks `no` on R4, which the brief puts out.
- Any other suite run 51049694464 reds; the other units and other builds carry them.
- Changing what any check grades, beyond the defect S4 finds behind a red arm.
- Raising the suite's 2442 s bound; the bound is the held plan's derivation, never this unit's.

### Edges

- **consumes-from** `TOOL-dSteadyHold-2` — the library views read of a tree whose HEAD names no
  commit; without it S3's four arms stay red.

## 4. Design

Each red arm is one of three classes. An arm whose expectation predates the kit's current output
follows the output, when the output is the kit's intended behaviour. A kit defect the arm caught is
fixed in the kit, and the arm stays as written. A red that only the runner shows is classed runner
environment, its log line quoted in the unit's acceptance ledger, and the suite is not waived.

S1 is the first class. The derivations `derive_engreads` and `_pykeys` in
`tools/memory-tree/check-memory-hygiene.test.sh@383e7725f3d5` read every `${NAME:-}` and every
`.get("NAME")` or `["NAME"]` dict read. Modules added since the last green read environment variables
and constants that way. `WSL_DISTRO_NAME` is the environment probe at
`tools/memory-tree/check-memory-hygiene.sh@172beead5cc3:641`. `MAP_ROOT` is already exempt from the
engine arm as the codebase-map kit's key and is missing from `_pyexempt`. The builder reads every
other name's reader before classing it. The exemption lists are asserted both ways by the arms, so a
name the modules stop reading reds as a stale exemption.

S2 is the first class. `row_grammar.py --check` prints `check {CHECK}:` lines, with `CHECK = 20`
(`tools/memory-tree/row_grammar.py@d7b2630c9064:98`), and the engine prints that capture as is
(`tools/memory-tree/check-memory-hygiene.sh@172beead5cc3:3593`). `chit` reads through `cblock`, which
opens only at `HYGIENE check <n> FAILED`. The three check 20 arms read the capture by its `check 20:`
prefix instead.

S3 is the second class, and it lands in `TOOL-dSteadyHold-2`. Commit `ad51a0eab7` moved
`library_views.read_armed_views` to read `memory.library-views` at `HEAD`. A tree with no commit
refuses, so `gen_build_index.py --write` writes no `memory/LIVE.md`, and every scaffold arm reds on
that missing file. The runbook scaffolds before the first commit, so an adopter meets the same red.

S4's arms each carry a red line in the log and nothing that classes it, so the class is read from a
direct run, never assumed.

### Files touched (estimate)

- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/.memory-tree.conf.example`
- `tools/memory-tree/check-memory-hygiene.sh`, only where S4 finds an engine defect
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, only where the engine moves

### Alternatives rejected

- Narrowing `_pykeys` to a `conf` receiver. Its comment block records why the receiver is
  unconstrained: a module reading a second kit's conf names it otherwise, and the narrow form misses it.
- Adding a `HYGIENE check 20 FAILED` heading to the engine. It moves a gate's output for every reader
  of check 20 to satisfy one arm, where the arm can read what check 20 prints.

## 5. Production-readiness checklist

- security — N/A: no write path, input or surface moves; the arms run in temporary fixtures.
- perf / scale — S5's bound is the one figure here, and it is measured only by the held run.
- error / empty / loading states — each parity arm keeps its empty-derivation refusal.
- observability — each exemption names its reason beside it, so a reader can see why a name is out.
- risks — an exemption added for a real conf key hides it from adopters; S1 reads each reader first.
- testing — AC1 to AC4 are direct observations; the whole suite is the owner's `slow suites:`.
- migration — N/A: no stored shape changes.
- user docs — N/A: the conf example gains a key only where S1 finds one, and then it is the doc.

## 6. Acceptance criteria

- **AC1** — When the `_pyparity` function and the `derive_engreads` loop are run alone over this
  kit, each copied out of the suite file, each prints no line.
  Red when: one of the S1 names is dropped from both the exemption list and the example.
- **AC2** — When `check-memory-hygiene.sh --only 20` runs over the `c20` fixture with a duplicate
  planted, the three strings the arms name are found in its `check 20:` lines.
  Red when: the arms read through `cblock` again.
- **AC3** — When `adopt-memory-tree.sh --scaffold` runs in a fresh repository with no commit, it exits
  0, writes `memory/LIVE.md`, and `check-memory-hygiene.sh` then exits 0 over that tree.
  Red when: the read at `HEAD` of `ad51a0eab7` is restored without `TOOL-dSteadyHold-2`.
- **AC4** — When each S4 arm's wrapped `check-memory-hygiene.sh` run goes alone over its fixture, its
  output holds the line the arm wants, or the unit's acceptance ledger quotes the runner-only log
  line that classes it.
  Red when: the S4 defect is left in place.
  fixture: each arm's own fixture, built by its own lines of the suite file.

## 7. Gates

`memory-hygiene self-test` · `memory hygiene` · `lexicon naming predicates` · `branch-guard self-test` · `recall floor` · `recall floor arms`

The close runs the bar once. The memory-hygiene self-test is a held suite: it runs only on the owner's
typed `slow suites:`, and until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.

## 10. Reuse audit

The seams are the suite's own derivations and fixtures, `_pyparity`, `derive_engreads` and the `c20`
fixture, each extended in place, and `TOOL-dSteadyHold-2`'s library-views read. Beyond them, no existing
seam fits: no shared helper classes an environment read against a conf key.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
