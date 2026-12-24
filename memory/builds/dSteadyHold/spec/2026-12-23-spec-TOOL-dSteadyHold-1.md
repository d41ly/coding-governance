# TOOL-dSteadyHold-1 — the memory-hygiene self-test green: its arms match the kit's current conf keys, scaffold render and check 20

**Status:** CLOSED · rev-2 · 2026-12-23 · node d · Tier-2 · base e0f261ed · streams tooling · closes TOOL-aBriskPreflight-15 TOOL-aPairedSlots-18 TOOL-aPrimedIndex-13

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyHold-1-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-1-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-agent-ledger.md) | log | TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 TOOL-dSteadyHold-11 |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-1.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-1.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-2.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-2.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-3.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-3.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-deviation-4.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-deviation-4.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-red-fix-1.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-dSteadyHold-1-widen-1.md](../build/2026-12-23-build-TOOL-dSteadyHold-1-widen-1.md) | widen | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-1-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-1-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-1-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-1-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-1-brief.md) | research | — |
| [2026-12-23-prompt-TOOL-dSteadyHold-1-fold.md](../prompts/2026-12-23-prompt-TOOL-dSteadyHold-1-fold.md) | research | — |
| [2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md](../reviews/2026-12-23-review-TOOL-dSteadyHold-1-diff-review-round1.md) | diff-review | TOOL-dSteadyHold-2 TOOL-dSteadyHold-3 TOOL-dSteadyHold-4 TOOL-dSteadyHold-5 TOOL-dSteadyHold-6 TOOL-dSteadyHold-7 TOOL-dSteadyHold-8 TOOL-dSteadyHold-9 TOOL-dSteadyHold-10 |

<!-- /gen:spec-records -->

## 1. Goal

The daily held job's run 51049694464 reds the memory-hygiene self-test at dcfa9270 and then kills it
at its 2442 s bound, DERIVED by the held-plan job of `.github/workflows/remote-ci.yml`. This unit
returns each red arm to green by fixing the kit or the arm, and classes any red no fix moves as runner
environment with the log line that shows it.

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
- **S2** — The three check 20 arms read the lines `row_grammar.py --check` prints. Check 20, cataloged at
  `doc.hygiene#the-check-catalog-all-in-tools-memory-tree-check-memory-hygiene-sh-this-file-is-the-prose-home`,
  prints `check 20:` lines with no `HYGIENE check <n> FAILED` heading for it, and `chit` reads only
  under that heading, so each arm reports `did not report`. The arms read check 20's own lines: each
  line opening `check 20:` and the indented rows that follow it. The `exit=` arms stay as they are.
  Observed by AC2.
- **S3** — The scaffold arms go green once a tree with no commit renders: `a freshly scaffolded tree
  is not clean`, `adopt-memory-tree.sh --scaffold did not complete`, `a tree built by
  adopt-memory-tree.sh --scaffold is not hygiene-clean` and the seed-across `AC1` arm. Two arms of S4's
  list are this class too, each rendering before its first commit: the `missing exact line: exit=0`
  arm over the readersclosed tree, and the `a green checks 17-19 run swallowed gotchas.py's NOT
  resolved line` arm over the young-invariant tree. All six trace to `library views refused · ... HEAD
  names no commit`, which `TOOL-dSteadyHold-2` removes. This unit edits no scaffold arm: the six are
  owed until `TOOL-dSteadyHold-2` lands, and any still red after it is classed at the owner's
  `slow suites:` run. Observed by AC3.
- **S4** — The remaining named arms are fixed in their kit or classed: `--offenders let the default
  mode's prose through`, `unexpected: 2026-08-01-build-ARCH-tFixture-1.md`, the two `did not key check
  18's ungated record under 17-19` arms, and the five build-records `missing:` arms of the
  `gov_record.py new` fixture. An arm a pass can reach is reproduced by a direct run of the command it
  wraps. The `--offenders` prose arm and the `tFixture-1` miss read the main fixture, which the suite's
  earlier lines build and a pass may not run, so both are owed to the `slow suites:` run. Of the five
  `missing:` arms, the `act-equal` arm is a kit defect fixed in its kit. The `xLeased` arms need the
  suite's remote fixture and are not reproduced. They and the `node-writer` and `door-header` arms are
  classed runner environment. Observed by AC4.
- **S5** — The suite runs to its last arm inside its bound. The log ends after the arm `check 3 admits
  the kit registries` with `KILLED at its 2442s bound`, DERIVED by the held plan. NOT OBSERVED by a
  pass criterion: only a whole run measures it, and that run is the owner's `slow suites:`. A kill
  there is classed by its last printed arm.

## 3. Non-goals (OUT)

- The `{prefix}` locator defect that grades held-red asks `no` on R4, which the brief puts out.
- Any other suite run 51049694464 reds; the other units and other builds carry them.
- Changing what any check grades, beyond the defect S4 finds behind a red arm.
- Raising the suite's 2442 s bound, DERIVED by the held plan and never by this unit.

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
opens only at `HYGIENE check <n> FAILED`. The three check 20 arms read the capture through
`tools/memory-tree/check-memory-hygiene.test.sh#check_c20_line` instead. It reads each line opening
`check 20:` and the indented lines that follow it, since the duplicate's `ARCH-tOne-2 at lines` row
prints indented under its `check 20:` line, and a prefix-only read would red that arm against a
correct gate.

S3 is the second class, and it lands in `TOOL-dSteadyHold-2`. Commit `ad51a0eab7` moved
`library_views.read_armed_views` to read `memory.library-views` at `HEAD`. A tree with no commit
refuses, so `gen_build_index.py --write` writes no `memory/LIVE.md`, and every scaffold arm reds on
that missing file. The runbook scaffolds before the first commit, so an adopter meets the same red.
This unit edits no scaffold arm, and the two S4-listed arms that render before their first commit
wait on the same fix.

S4's arms each carry a red line in the log and nothing that classes it, so the class is read from a
direct run, never assumed. The `act-equal` arm is the second class.
`tools/memory-tree/shape_run.py --fixture --plant act-equal` refused with `Origin is outside the act
form's fields` and wrote nothing, because the door writes `Origin` on every typed record and the act
form's check exempted only `Made-by`.
`tools/memory-tree/build_records.py#check_shape_run_fields` admits `Origin` beside `Made-by` on an act
form, so the plant writes its record and prints `exists memory/builds/bFix/build/`. The loosening
admits only the door's own field: every other field outside `SHAPE_ACT_FIELDS` still refuses.

### Files touched (estimate)

- `tools/memory-tree/check-memory-hygiene.test.sh`
- `tools/memory-tree/.memory-tree.conf.example`
- `tools/memory-tree/build_records.py`, the act form's field check in `check_shape_run_fields`
- `tools/memory-tree/check-memory-hygiene.sh`, only where S4 finds an engine defect
- `memory/guides/SESSION-KICKOFF.md`, its `last-audit` re-stamp, only where the engine moves

### Alternatives rejected

- Narrowing `_pykeys` to a `conf` receiver. Its comment block records why the receiver is
  unconstrained: a module reading a second kit's conf names it otherwise, and the narrow form misses it.
- Adding a `HYGIENE check <n> FAILED` heading for check 20 to the engine. It moves a gate's output for every reader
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
  planted, the three strings the arms name are found in its `check 20:` lines or the indented lines
  that follow each, as `check_c20_line` reads them.
  Red when: the arms read through `cblock` again.
- **AC3** — When `adopt-memory-tree.sh --scaffold` runs in a fresh repository with no commit, it exits
  0, writes `memory/LIVE.md`, and `check-memory-hygiene.sh` then exits 0 over that tree. This unit
  edits no scaffold arm: the green half is owed until `TOOL-dSteadyHold-2` lands, and the pass
  observes the red half, `gen_build_index.py --write` refusing with `HEAD names no commit` and writing
  no `memory/LIVE.md`.
  Red when: the read at `HEAD` of `ad51a0eab7` is restored without `TOOL-dSteadyHold-2`.
- **AC4** — When each S4 arm a pass can reach has its wrapped run go alone over its fixture, its
  output holds the line the arm wants, or the unit's acceptance ledger quotes the runner-only log
  line that classes it. The `--offenders` prose arm and the `tFixture-1` miss read the main fixture
  and are owed to the `slow suites:` run. The `xLeased` arms are not reproduced, and they and the
  `node-writer` and `door-header` arms are classed runner environment.
  Red when: the S4 defect is left in place.
  fixture: each arm's own fixture, built by its own lines of the suite file.

## 7. Gates

`memory-hygiene self-test` · `memory hygiene` · `lexicon naming predicates` · `branch-guard self-test` · `recall floor` · `recall floor arms` · `policy fixtures`

The close runs the bar once. The memory-hygiene self-test is a held suite: it runs only on the owner's
typed `slow suites:`, and until then it is named owed. No arm is new, so no `New arm:` line is owed.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft, from the held-step log of run 51049694464 and the code at e0f261ed.
- rev-2 · 2026-12-23 · §1 · §2 S2 S3 S4 S5 · §3 · §4 · AC2 AC3 AC4 · §7 · the fold of
  `2026-12-23-prompt-TOOL-dSteadyHold-1-fold`, folding `2026-12-23-build-TOOL-dSteadyHold-1-deviation-1`
  (AC2 and S2 read the indented rows under each `check 20:` line),
  `2026-12-23-build-TOOL-dSteadyHold-1-deviation-2` (§4 names the `build_records.py` act-form fix),
  `2026-12-23-build-TOOL-dSteadyHold-1-deviation-3` (AC3 owed to `TOOL-dSteadyHold-2`, two S4 arms
  classed with S3) and `2026-12-23-build-TOOL-dSteadyHold-1-deviation-4` (AC4's owed and runner-classed
  arms). §7 names `policy fixtures`, whose guard holds `build_records.py`. The suite's bound is marked
  DERIVED on its lines, and check 20 cites the check catalog's tag.

## 10. Reuse audit

The seams are the suite's own derivations and fixtures, `_pyparity`, `derive_engreads` and the `c20`
fixture, each extended in place, and `TOOL-dSteadyHold-2`'s library-views read. Beyond them, no existing
seam fits: no shared helper classes an environment read against a conf key.

Recall terms used: "why do the records kits' held self-test suites red on the daily held job runner"
--terms "held self-test red daily job runner environment 8.3 TEMP MSYS TMPDIR fixture stale arm"
