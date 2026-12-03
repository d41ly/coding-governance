# TOOL-aMendedHold-19 — the product-test contract grades on the catalogue defaults where no policy kit sits beside the run-gates kit

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 18

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-02-prompt-TOOL-aMendedHold-1-brief.md](../prompts/2026-12-02-prompt-TOOL-aMendedHold-1-brief.md) | research | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |
| [2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md](../reviews/2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1.md) | diff-review | TOOL-aMendedHold-1 TOOL-aMendedHold-3 TOOL-aMendedHold-4 TOOL-aMendedHold-5 TOOL-aMendedHold-6 TOOL-aMendedHold-7 TOOL-aMendedHold-8 TOOL-aMendedHold-9 TOOL-aMendedHold-10 TOOL-aMendedHold-11 TOOL-aMendedHold-12 TOOL-aMendedHold-13 TOOL-aMendedHold-14 TOOL-aMendedHold-15 TOOL-aMendedHold-16 TOOL-aMendedHold-17 TOOL-aMendedHold-18 TOOL-aMendedHold-20 TOOL-aMendedHold-21 TOOL-aMendedHold-22 TOOL-aMendedHold-23 TOOL-aMendedHold-24 TOOL-aMendedHold-25 TOOL-aMendedHold-26 TOOL-aMendedHold-27 TOOL-aMendedHold-28 TOOL-aMendedHold-29 TOOL-aMendedHold-30 |

<!-- /gen:spec-records -->

## 1. Goal

The leg `run-gates adopter e2e` fails where it applies the run-gates kit alone to a scratch target:
the deployer exits 1 because a leg the kit ships, `product-test contract (tests.product)`, is red
there. The contract's checker refuses in any tree with no policy kit, and the run-gates kit requires
none. The checker reads the two catalogue defaults from its own constants where no policy kit
resolves, says so, and grades the manifest as it does elsewhere.

## 2. Scope (IN)

- **S1** — `tools/run-gates/product_tests.py#read_product_value` returns `declared-with-runners`
  where no policy kit resolves beside the kit, with a `where` reading `the catalogue default · no
  policy kit resolves beside this kit`. Observed by AC1.
- **S2** — `tools/run-gates/product_tests.py#read_levels` returns `unit`, `integration`, `e2e` and
  `performance` where no policy kit resolves. Observed by AC1.
- **S3** — A policy kit that resolves and whose catalogue does not read, or lacks a row, is refused
  at exit 2 as before. Observed by AC2.
- **S4** — `product_tests.py#run_fixture` gains one case, `inline defaults`, which holds the two
  constants equal to the catalogue's `tests.product` default and the `allowed.of` list of
  `tests.landing-levels`. Observed by AC3.
- **S5** — The module's header and the paragraph `The product-test contract` of
  `tools/run-gates/README.md` state the read with no policy kit. Observed by AC4.
- **S6** — The suite's no-govkit target is built: the deployer's apply exits 0 over a target holding
  this kit alone. Observed by AC5.

## 3. Non-goals (OUT)

- No edit to `tools/run-gates/adopt-run-gates.test.sh`. Its section 8 builds the install the kit
  declares it supports, and it is right to fail.
- No `requires` row added to `tools/run-gates/kit.toml`, and no change to which legs the kit ships.
- No change to `tools/govkit/govkit.py`. Reporting a leg that is new and red after an install is
  the deployer working, and `govkit.py#exempt_leg` gains no case.
- No change to what `check` reds on under any value of `tests.product`.
- No kit version bump. Versions are minted at landing, and nothing lands in this build.
- No speed-up of the leg.

## 4. Design

### The reading, diagnosed

The base record's line for this leg is cut at 400 characters and shows the intake's output alone.
The leg's kept log of 2026-12-03 holds the rest: the apply that follows the intake lands 26 files (PINNED),
runs every phase to the receipt, and ends on the two lines below at exit 1.

```text
govkit: leg 'product-test contract (tests.product)' did not exist before this install and is red after
govkit: 1 problem(s)
```

Section 8 of the suite applies this kit alone to a fresh target through the deployer and owes exit
0 (`tools/run-gates/adopt-run-gates.test.sh@b67b0f354c05:446`). The five arms after it pass at the
base.

The kit's descriptor ships that leg to every target, its argv `product_tests.py check`
(`tools/run-gates/kit.toml@e25633567d14:278`). The checker reads both of its inputs through the
policy kit's catalogue, and a policy kit that does not resolve is a refusal
(`tools/run-gates/product_tests.py@d3594fd6ed09:213`). Its `main` turns the refusal into exit 2
(`tools/run-gates/product_tests.py@d3594fd6ed09:518`), which the target's runner reads as a red leg.

A probe on 2026-12-03 ran the suite's intake and apply by hand over a scratch target, then ran the
checker in the landed tree. It printed `product tests: refused · no policy kit holding policy.py in
this install` and exited 2. PINNED, measured 2026-12-03 on node `a`.

Section 8 landed with commit f08675df4, TOOL-dWitnessedBar-45, on 2026-11-19. The contract and its
leg landed the day after with commit f7526f6d8, TOOL-dWitnessedBar-9, so the target has been
unbuildable since then.

### Product or suite

The defect is in the product code. The kit declares no required kit
(`tools/run-gates/kit.toml@e25633567d14:16`), and the row below it records why: a plain `requires`
would add an install dependency to a kit an adopter may run alone. A leg that kit ships cannot pass
in that install. The suite builds exactly that install and reports it.

### The fix

The kit already has a rule for a policy read with no policy kit beside it, and the checker does not
follow it. `verdict_backends.py` holds the catalogue default of `verdict` as a constant and reads it
only where no policy kit resolves, saying so on one line
(`tools/run-gates/verdict_backends.py@beb5bb24b921:115`). `verdict_flow.py` does the same for
`verdict.red-route` (`tools/run-gates/verdict_flow.py@568aefd96959:531`). The checker gains the same
two-step read.

| Constant | Value | The catalogue row it copies |
|---|---|---|
| `WITH_RUNNERS`, which the module holds already | `declared-with-runners` | the `default` of `tests.product` |
| `LEVELS_DEFAULT`, new | `unit`, `integration`, `e2e`, `performance` | the `allowed.of` of `tests.landing-levels` |

Only the unresolved kit takes the constants. The catalogue that does not parse, the missing row and
the value outside the allowed set keep their refusals, since each is a broken install and not an
absent kit.

`leg_factory.py` reads the same value through `read_product_value` where a runner detects a level
(`tools/run-gates/leg_factory.py@29bce5462571:476`), so a target with a detected runner
and no policy kit stops refusing there as well.

The same 2026-12-03 probe replaced the two readers in memory with the constants and ran
`run_check` in the landed target. It printed the three lines below and returned 0. PINNED, measured
2026-12-03 on node `a`.

```text
product tests: tests.product = declared-with-runners · the catalogue default · no policy kit resolves beside this kit
0 product-test legs declared
product tests: green
```

The contract checks as much as before in every tree that holds a policy kit, and more than before
in one that holds none: there it now grades each row carrying `level` against the four levels and
each detected runner against the manifest, where it graded nothing and exited 2.

The two constants restate catalogue facts, so `run_fixture` compares them with the catalogue on
every run of gov's own leg, where the policy kit resolves. The case prints `case inline defaults:
green` and fails naming both values when they differ.

No page under `help/` moves. `help/reference/policy.md` states the key's values, which do not
change, and the kit's README owns the reader's behaviour.

### Alternatives rejected

- `requires = ["policy"]` on the run-gates kit. Fork F2 of TOOL-dTotalRecall-5 declined a `requires`
  on this kit for the same reason the descriptor records, and chose a resolved read with an inline,
  parity-held fallback.
- Printing `not graded here` and exiting 0 with no policy kit. That is a new skip, which this
  build's rules forbid, and the manifest's rows would go ungraded.
- Applying the suite's target with the policy kit as well. The arm would stop observing the install
  it names, and an adopter's run-gates-alone install would stay red.
- An exemption for the leg in `govkit.py#exempt_leg`. That is a new exemption, forbidden here.

### Files touched (estimate)

- `tools/run-gates/product_tests.py`
- `tools/run-gates/README.md`

## 5. Acceptance criteria

- **AC1** — When a scratch tree holding a git repository, a copy of `tools/run-gates` at
  `tools/run-gates` and a `tools/gate-legs.json` reading `[]` runs `python
  tools/run-gates/product_tests.py check`, it exits 0 and prints `tests.product =
  declared-with-runners · the catalogue default · no policy kit resolves beside this kit`, then `0
  product-test legs declared`.
  Red when: the checker refuses with no policy kit, where it exits 2 naming `no policy kit holding
  policy.py`, the base reading.
  - `fixture:` the tree goes under `%TEMP%` at a short name, never inside the worktree.
- **AC2** — When the AC1 tree also holds a directory `tools/policy` with a `policy.py` and a
  `catalogue.toml` reading `[[key`, the same command exits 2 and prints a line opening `product
  tests: refused · the policy kit's catalogue.toml does not read`.
  Red when: a policy kit that resolves and does not read is graded on the constants.
  - `figure:` PINNED. The base module gives this reading already, measured 2026-12-03 on node `a`.
- **AC3** — When `python tools/run-gates/product_tests.py check --fixture` runs in gov, its output
  holds the line `case inline defaults: green`, and with `LEVELS_DEFAULT` edited in a scratch copy
  of the module to drop `performance`, the scratch copy prints a `FAIL case inline defaults` line.
  Red when: a constant differs from its catalogue row and the case reads green.
  - `cost:` the fixture plants seven scratch repositories; its leg's ceiling is 300 s (PINNED).
  - `fixture:` the scratch copy sits beside copies of `regen.py` and `leg_factory.py` under the
    run's scratch directory, and the tree is not edited for the red reading.
- **AC4** — When `grep -c 'no policy kit resolves beside this kit' tools/run-gates/README.md
  tools/run-gates/product_tests.py` runs, each file's count is at least 1, and the module's header
  no longer lists `no policy kit` among its exit 2 refusals.
  Red when: the header still names the refusal this unit removed.
- **AC5** — When the leg `run-gates adopter e2e` runs alone at the fix commit, it exits 0 and prints
  `PASS (23 assertions)`, where the base run printed `FAIL (run-gates adopter e2e, 23 assertions)`.
  Red when: the line `the no-govkit target was not built` appears.
  - `permission:` the main loop runs the leg under the owner's typed opt-in; a role agent runs no
    suite.
  - `figure:` DERIVED. 23 is the suite's `FLOOR_ASSERTIONS`, and both lines are read from the two
    runs' logs.

## 6. Gates

The main loop observes the first leg below alone at the close, by its argv in
`tools/gate-legs.json` with `{prefix}` as `tools`: exit 1 at the base, exit 0 at the fix commit, 23
assertions at both. Both readings land under `build/`. That suite carries the slow-suite block, so
its run needs the owner's typed opt-in. Its section 8 arm is red at the base and is the regression
arm for S1, S2 and S6. The second leg carries the new case, which the main loop observes RED on its
staged break and GREEN restored.

`run-gates adopter e2e` · `product-test contract (tests.product)`

New arm: tools/run-gates/product_tests.py · covers AC3 · `LEVELS_DEFAULT` edited to drop one level, where the case reads `FAIL case inline defaults` and the fixture exits 1 · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft.

## 9. Reuse audit

The seam is the run-gates kit's own rule for a policy read with no policy kit, held today by
`DEFAULT_BACKEND` of `tools/run-gates/verdict_backends.py` and `RED_ROUTE_DEFAULT` of
`tools/run-gates/verdict_flow.py`, and the checker's own `run_fixture`, which already carries one
case beyond the planted table; the unit extends both and builds no new mechanism.
`tools/codebase-map/reuse_lookup.py "a scratch target applied by the deployer with one kit and no
govkit"` ranked `resolve_kit_dir`, the resolver whose `LookupError` the two readers already catch.
Recall returned TOOL-dWitnessedBar-45 for the suite's section 8, TOOL-dWitnessedBar-9 for the
contract, and fork F2 of TOOL-dTotalRecall-5 for the declined `requires`.

Recall terms used: resolve_python floor probe deadpy coverage_join requires memory-tree
extract_runner_function run_bash no-govkit leg_factory intake apply
