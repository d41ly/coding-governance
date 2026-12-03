# TOOL-aMendedHold-32 — the product-test fixture runs the checker where no policy kit resolves and reads its line and refusals as literals

**Status:** CLOSED · rev-1 · 2026-12-03 · node a · Tier-1 · base 41554698 · streams tooling · order 31

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-03-build-TOOL-aMendedHold-32-red-fix-1.md](../build/2026-12-03-build-TOOL-aMendedHold-32-red-fix-1.md) | red-fix | — |

<!-- /gen:spec-records -->

## 1. Goal

Item M2 of the closing review `2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1` found that
the no-policy-kit branch unit 19 added to `tools/run-gates/product_tests.py` has no check that can
fail on what it returns. The contract's own fixture gains three cases that run the checker in a tree
where no policy kit resolves, or where one resolves and does not read. Each case holds the printed
output to literals, so a changed value, `where` line, level list or refusal reads red on the bar.

## 2. Scope (IN)

- **S1** — `tools/run-gates/product_tests.py#run_fixture` gains the case `no policy kit`. It plants a
  git repository holding a copy of every `*.py` file of the kit at `tools/run-gates/` and a
  `tools/gate-legs.json` of two rows, `a` at level `unit` and `b` at level `smoke`. It runs `check`
  there in a child process. It reads green only when the child exits 1 and its stdout lines equal the
  six literal lines of §4. Observed by AC1, AC2, AC3 and AC4.
- **S2** — The case `policy kit catalogue does not read` adds `tools/policy/policy.py` and a
  `tools/policy/catalogue.toml` reading `[[key` to the same tree. It reads green only when the child
  exits 2 and its one stdout line opens with the literal prefix of §4. Observed by AC1 and AC5.
- **S3** — The case `policy kit catalogue lacks a row` rewrites that catalogue to one `[[key]]` row
  named `tests.landing-levels`. It reads green only when the child exits 2 and its stdout is the one
  literal line of §4. Observed by AC1 and AC5.
- **S4** — The three cases run only where `run_fixture` is given no case name, as `wrapped manifest`
  and `inline defaults` do. Each prints `case <label>: green|red`, a red one adds a `  FAIL case
  <label>: ` line naming what it read, and each counts in the summary line. Observed by AC1.

## 3. Non-goals (OUT)

- No change to the branch under test: `read_product_value`, `read_levels`, `check_policy_kit`,
  `read_catalogue_row`, `WITH_RUNNERS`, `LEVELS_DEFAULT` and `NO_KIT_WHERE` keep their text.
- No edit to `tools/run-gates/adopt-run-gates.test.sh`. Its section 8 keeps covering a crash or a
  refusal in the branch.
- No edit to `tools/run-gates/README.md`. Its sentence about the value's line is held once the case
  holds the same words as a literal.
- No new leg, guard, case selector or CLI flag. The new cases are not selectable by name.
- No work on items M1, M3 or L1 of the same review. Unit 31 holds M1, and M3 and L1 are records.
- No kit version bump. Versions are minted at landing.

## 4. Design

### Product or suite

The defect is in the suite. The contract's fixture, `run_fixture`, is what the leg `product-test
contract (tests.product)` runs (`tools/gate-legs.json`, its argv ends `check --fixture`). Its only
case that names the new constants, `inline defaults`, calls `read_catalogue_row`, which refuses where
no policy kit resolves. So it runs only where a kit resolves and never enters either early return
(`tools/run-gates/product_tests.py@424c41373dd4:518`). The branch itself behaves as unit 19's spec
states, as the probe below shows.

### How the branch is reached

`check_policy_kit` answers False only where `resolve_kit_dir` raises `LookupError`
(`tools/run-gates/product_tests.py@424c41373dd4:234`). That resolver reads a receipt at the
repository root, then probes `<here>/policy/policy.py` and `<here>/../policy/policy.py`
(`tools/run-gates/leg_factory.py@29bce5462571:267`). In gov the second probe finds `tools/policy`, so
no in-process call reaches the branch. A copy of the kit's python files at `tools/run-gates/` in a
fresh repository has no receipt and no sibling `policy`, so its `check` takes the branch through the
real resolver. Copying every `*.py` of the kit, read from `HERE` at run time, keeps the import
closure derived. A hand-named list of three modules would restate the import walk by hand, which is
item M1's class.

The child is `sys.executable` on the copied `product_tests.py check`, with `cwd` at the planted top,
`env` from `derive_git_env`, `timeout` `BOUND`, and stdout decoded as UTF-8 and split with
`splitlines`. Its `main` finds the top by walking to `.git`, and `regen.read_descriptors` lists
descriptors with `git ls-files` (`tools/run-gates/regen.py@28f415f89722:114`). So the top is made
with `run_git(top, "init", "-q", "-b", "main")` and nothing is committed: no descriptor is listed and
no runner is detected.

### The literals

A probe on 2026-12-03 planted exactly the S1 tree under `%TEMP%` and ran the copied checker. The
three readings below are what each case holds. PINNED, measured 2026-12-03 on node `a`.

Case `no policy kit`, exit 1, these six lines and no others:

```text
product tests: tests.product = declared-with-runners · the catalogue default · no policy kit resolves beside this kit
  'a' · level unit
  'b' · level smoke
2 product-test legs declared
product tests: red · row 'b' carries level 'smoke', outside unit, integration, e2e, performance
product tests: red
```

The first line holds the value and the `where` text. The fifth holds the four levels and their order,
and row `a` being absent from it holds that `unit` is among them.

Case `policy kit catalogue does not read`, exit 2, one line opening with this prefix. The rest of the
line is `tomllib`'s message, which the case does not hold.

```text
product tests: refused · the policy kit's catalogue.toml does not read: 
```

Case `policy kit catalogue lacks a row`, exit 2, this one line:

```text
product tests: refused · the policy kit's catalogue holds no tests.product row
```

The fixture spells all three as string literals. It never builds them from `NO_KIT_WHERE`,
`WITH_RUNNERS` or `LEVELS_DEFAULT`, so an edit of a constant's text reads red.

### Inventory

| Name | Kind | Where |
|---|---|---|
| `run_no_kit_cases` | function, `(scratch) -> [(label, why)]`, an empty `why` reading green | `tools/run-gates/product_tests.py`, called from `run_fixture` |
| `no policy kit` | fixture case label | printed by `run_fixture` |
| `policy kit catalogue does not read` | fixture case label | printed by `run_fixture` |
| `policy kit catalogue lacks a row` | fixture case label | printed by `run_fixture` |

`run_no_kit_cases` plants one tree under the fixture's `scratch` and runs the three cases on it in
the order of §2, each rewriting only `tools/policy`. `run_fixture` turns each pair into its `case`
line, adds a `FAIL` line where `why` is not empty, and counts it as `inline defaults` is counted.

### Files touched (estimate)

- `tools/run-gates/product_tests.py`

### Alternatives rejected

- Swapping the module global `resolve_kit_dir` for one raising `LookupError` and calling the readers
  in process. The skeptic judged this INSTANCE-ONLY: it compares the `where` line with `NO_KIT_WHERE`
  itself, so an edit of that text stays green. It also skips the real resolver and `main`'s print.
- Asserting `read_product_value(top) == (WITH_RUNNERS, NO_KIT_WHERE)`. That compares each constant
  with itself.
- Copying `product_tests.py`, `regen.py` and `leg_factory.py` by name. That is item M1's hand-named
  closure.
- A new arm in `tools/run-gates/adopt-run-gates.test.sh`. It is a held slow suite, so the arm would
  not run on the bar.

## 5. Acceptance criteria

- **AC1** — When `python tools/run-gates/product_tests.py check --fixture` runs in gov, it exits 0
  and prints `case no policy kit: green`, `case policy kit catalogue does not read: green`, `case
  policy kit catalogue lacks a row: green` and `product tests: fixture · 12 of 12 cases read as
  planted`.
  Red when: any of the three cases is absent, reads red, or is left out of the count.
  - `cost:` the fixture plants seven scratch repositories and now one more; its leg's ceiling is
    300 s (PINNED).
  - `figure:` DERIVED. 12 is the seven rows of `CASES` plus the five cases run with no case name,
    re-derived by counting the `case ` lines of the same output.
- **AC2** — When the no-kit return of `read_product_value` is edited to return `"none"` and the AC1
  command runs, it prints a `FAIL case no policy kit` line and exits 1.
  Red when: the case reads green on a changed value.
  - `fixture:` the edit is staged in the worktree after the unit's commit and undone with `git
    checkout -- tools/run-gates/product_tests.py`, since the case copies the kit's files from the
    tree.
- **AC3** — When `NO_KIT_WHERE` is edited to drop the words `beside this kit` and the AC1 command
  runs, it prints a `FAIL case no policy kit` line and exits 1.
  Red when: the case builds its expected line from the constant, so the edit reads green.
  - `fixture:` staged and undone as in AC2.
- **AC4** — When `LEVELS_DEFAULT` is edited to drop `performance` and the AC1 command runs, it
  prints both `FAIL case no policy kit` and `FAIL case inline defaults` and exits 1.
  Red when: only `inline defaults` reads the dropped level.
  - `fixture:` staged and undone as in AC2.
- **AC5** — When `check_policy_kit` is edited to `return False` and the AC1 command runs, it prints
  `FAIL case policy kit catalogue does not read` and `FAIL case policy kit catalogue lacks a row`,
  and exits 1.
  Red when: a policy kit that resolves and does not read is graded on the constants and the two
  cases read green.
  - `fixture:` staged and undone as in AC2.

## 6. Gates

`product-test contract (tests.product)`

New arm: tools/run-gates/product_tests.py · covers AC2 AC3 AC4 AC5 · the no-kit return of `read_product_value` edited to `"none"`, where the fixture prints `FAIL case no policy kit` and exits 1 · none

## 7. Open questions

none

## 8. Revision log

- rev-1 · 2026-12-03 · initial draft, from item M2 of
  `2026-12-03-review-TOOL-aMendedHold-1-diff-review-round1`.

## 9. Reuse audit

The seam is `run_fixture` of `tools/run-gates/product_tests.py`, whose block for a run with no case
name already holds two one-off cases, and its `run_git`, which plants the repository. The unit
extends both and builds no new mechanism. `tools/codebase-map/reuse_lookup.py "a fixture case that
runs the checker in a scratch tree with no policy kit beside it"` ranked `resolve_kit_dir`, the
resolver whose `LookupError` the case reaches, and `run_git`. No sibling reader of the kit holds a
fixture case for its own no-kit fallback: `verdict_backends.py` and `verdict_flow.py` were searched
for one.

Recall terms used: resolve_kit_dir LookupError no policy kit catalogue default fixture case scratch
tree run_fixture refusal
