# TOOL-dSteadyBar-5 — the pre-push self-test copies the whole policy reader into its fixtures, and its three other reds follow

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 5 · closes TOOL-aBriskPreflight-14 TOOL-aPairedSlots-17 TOOL-aPrimedIndex-12

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-5-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-5-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-5-deviation-9.md](../build/2026-12-23-build-TOOL-dSteadyBar-5-deviation-9.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-5-red-fix-1.md](../build/2026-12-23-build-TOOL-dSteadyBar-5-red-fix-1.md) | red-fix | — |
| [2026-12-23-build-TOOL-dSteadyBar-5-widen-1.md](../build/2026-12-23-build-TOOL-dSteadyBar-5-widen-1.md) | widen | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-prompt-TOOL-dSteadyBar-5-1-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-5-1-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-5-2-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-5-2-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-5-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-5-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-6 TOOL-dSteadyBar-7 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

`.githooks/pre-push.test.sh` is red on the daily held job because its fixtures copy a policy reader
that no longer runs without a module they leave behind. This unit makes every fixture copy the
whole reader, derived from its source, and mends the three smaller reds beside it, so the suite
grades the hook again.

## 2. Scope (IN)

- **S1** — One helper, `write_policy_kit <dest dir>`, copies the policy kit's reader into a fixture.
  The file list `POLICY_COPY` is derived once from the kit: `policy.py`, each module beside it that it
  imports, and each data file beside it except the kit descriptor. The eight hand-written `cp` sites
  call the helper, and `FX_INPUTS` takes the same list. Observed by AC1, AC2 and AC3.
- **S2** — One new arm, `PK`, commits a copy the helper made and asks it for `verdict.blocks`. A copy
  that does not answer reds there by name. Observed by AC1.
- **S3** — The ENVIRONMENT arm of TOOL-cFencedWalk-1 AC4 builds its own fixture at `own-only`, so the
  push before it cannot move the policy it reads. Observed by AC4.
- **S4** — `GOV_ACT` joins `BAR_INERT_KNOBS`, with its reason in the comment above the list. Observed by
  AC5.
- **S5** — The `FX` arm reads both sides of its two path comparisons through one helper,
  `read_native_dir`, so a short 8.3 name and its long name compare equal. Observed by AC6.
- **S6** — The suite is green on the daily held job at the default branch's tip, which is the accept line
  of all three asks. NOT OBSERVED by this unit: the job runs on the default branch after the owner's
  landing.

## 3. Non-goals (OUT)

- `.githooks/pre-push`. No line of the hook is wrong, and this unit edits no product code.
- Installing `secret_scan.py` in the fixtures. The "secret scan did NOT run" line that opens each red
  message is a notice; the arms that pass print it too.
- The same short copy list in other files: `tools/run-gates/verdict_backends.py`,
  `.githooks/pre-push.runlog.test.sh` and `tools/check-line-length.test.sh` belong to units 2, 7 and 9.
  The suites of the roles and unattended kits that carry it are outside this build.
- A copy helper shared across kits. Each suite ships on its own and carries its helpers inline.
- Any whole-suite run without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The reds were read from the held job's log of run 51049694464 at `dcfa9270`, and each cause was then
reproduced on node d on 2026-12-23 with excerpts of the suite. An excerpt is the suite's own setup
followed by one failing section, run from the scratchpad.

| Arms | Cause | Class |
|---|---|---|
| `IR`, `SEL`, `BG` selection, `BP`, `FL` AC5, the secret scan's AC3, AC5 and AC6 | the copied `policy.py` exits 2, naming `presets.py` | own |
| `H49` class | the runner reads `GOV_ACT` and no set names it | own |
| `FX` | one side of the comparison is a short 8.3 path and the other is long | runner trait, mended in the arm |
| `IR` ENVIRONMENT, newer than the logged run | the arm before it lands `every-red` at R | own, hidden by the first row |

**The policy copy.** `tools/policy/policy.py#validate` imports `presets` for every policy file since
TOOL-dWellOiledMachine-54, and reports a failed import as a problem of the file. Eight sites in the
suite copy `policy.py`, `budgets.py`, `catalogue.toml` and `caps.toml`, so the copied reader refuses
every file. The hook then reads each key at its strictest value: `verdict.blocks` reads `every-red`
and the secret scan cannot read `runtime.secret-home`. Adding `presets.py` makes the copy answer.
The `DOCS` park arm hides the same fault: it expects `every-red`, which an unread policy also gives, so it
passes without reading its fixture's declaration.

**The knob.** `add_health_event`, inlined in `tools/run-gates/run-gates.sh`, reads `GOV_ACT` as the key
of a health-log line. It selects no leg and decides no verdict, so it is inert, beside `GOV_RUNLOG`.

**The short name.** The hosted runner's `TEMP` is spelled `C:/Users/RUNNER~1/...`. `git config` stores the
path as given, and `pwd -W` prints the long name. On node d, `pwd -W` in `C:/PROGRA~1/Git` prints
`C:/Program Files/Git`, which is the same trait.

**The hidden red.** The arm at `.githooks/pre-push.test.sh@50579a13:1768` pushes again from the fixture of
the arm before it. That arm committed `every-red` to its branch and landed it, so R now declares
`every-red` and an ENVIRONMENT red is blocked. The arm was added after the logged run, and the
broken copy hid it.

### The change

The list is derived where the kit root is already resolved, before `FX_INPUTS`:

```bash
POLICY_COPY=()
for _pk_f in policy $(sed -nE 's/^ *(import|from) ([a-z_]+).*/\2/p' "$SRC/$KIT_REL/$PK/policy.py" | sort -u); do
  [ ! -f "$SRC/$KIT_REL/$PK/$_pk_f.py" ] || POLICY_COPY+=("$SRC/$KIT_REL/$PK/$_pk_f.py")
done
for _pk_f in "$SRC/$KIT_REL/$PK"/*.toml; do [ "${_pk_f##*/}" = kit.toml ] || POLICY_COPY+=("$_pk_f"); done
write_policy_kit() { mkdir -p "$1" && cp "${POLICY_COPY[@]}" "$1/"; } # <dest dir>
```

At the base the list holds six files: `policy.py`, `budgets.py`, `presets.py` and the three `.toml` data
files. `FX_INPUTS` takes the list, so a change to `presets.py` re-keys the shared fixture templates.

`PK` sits just before the `IR` section. It fills a fresh repository with `write_policy_kit`, writes a
policy file declaring `verdict.blocks = "every-red"`, commits both, and runs the copy's
`policy.py get verdict.blocks --rev HEAD`. It passes on exit 0 and `every-red`, and its red prints the
reader's own message. It sees a module the derivation misses, whatever shape its import takes.

`read_native_dir <dir>` prints `pwd -W` after a `cd` in a subshell, or `pwd` where `-W` is unknown, and
nothing for a directory that does not exist. The `FX` arm also requires each value it reads to be
non-empty, so two empty answers never compare equal.

### Inventory

| Name | Kind | Graded by |
|---|---|---|
| `write_policy_kit` | shell function | `lexicon naming predicates` |
| `read_native_dir` | shell function | `lexicon naming predicates` |
| `POLICY_COPY` | shell array | no cell grades a shell variable |

### Files touched (estimate)

- `.githooks/pre-push.test.sh`
- `memory/project/shell-role.txt`, the suite's row widened: the ledger holds each file at its measured count
  with no slack, and the suite grew past it
- `memory/builds/dSteadyBar/build/2026-12-23-build-TOOL-dSteadyBar-5-widen-1.md`, the widen record of that row

### Alternatives rejected

- Adding `presets.py` to the eight lists. The next import breaks the same arms again, and each red names
  the hook rather than the copy.
- Copying the policy kit whole. The descriptor, the adopter and the self-tests would enter every fixture
  tree, and the kit resolver reads descriptors.
- Making `policy.py` tolerate a missing `presets.py`. It would let a damaged install validate a file it
  never checked.
- Clearing `GOV_ACT` in the hook. The health line of a pushed bar would lose the act that caused it.

## 5. Production-readiness checklist

- security — N/A: a test file. The secret scan's arms generate their value per run, as before.
- perf / scale — one `sed`, one `sort` and one extra scratch repository per suite run.
- error / empty / loading states — an empty or short copy reds at `PK` with the reader's message.
- observability — `PK` names the cause that some forty arms used to report indirectly.
- risks — the derivation reads column-aligned `import` lines only; `PK` is what catches any other form.
- testing — §6, by excerpts of the suite; the whole suite is owed on the owner's opt-in.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When `policy.py get verdict.blocks --rev HEAD` runs in a committed repository that
  `write_policy_kit` filled, it exits 0 and prints the declared value.
  Red when: `presets.py` is dropped from `POLICY_COPY`; the reader exits 2 and names it.
- **AC2** — When `grep -n 'PK/budgets.py' .githooks/pre-push.test.sh` runs, it prints nothing, and
  `write_policy_kit` is called at each of the eight former sites.
  Red when: one site keeps its own list.
  figure: eight is PINNED, counted at the base on 2026-12-23.
- **AC3** — When an excerpt holding the suite's setup and its `IR`, `SEL`, `BG` selection, `BP`, `FL` and
  secret-scan sections runs under `bash`, it prints no `FAIL` line.
  Red when: the same excerpt is cut from the base's suite; every section prints `FAIL` lines.
  cost: about ten minutes, the sections run side by side.
  fixture: the excerpt is written under the scratchpad, and it is never the whole suite.
- **AC4** — When the `IR` excerpt reaches the ENVIRONMENT push, `verdict.blocks` at R reads `own-only` and
  the arm prints its `ok` line.
  Red when: the arm pushes from the fixture of the MIXED arm; R reads `every-red` and the push is
  blocked.
- **AC5** — When `check_knob_classes` reads the shipped runner, it prints nothing.
  Red when: `GOV_ACT` leaves `BAR_INERT_KNOBS`; the line `unclassified-or-twice GOV_ACT (0)` prints.
- **AC6** — When `read_native_dir` is given `C:/PROGRA~1` and then `C:/Program Files`, it prints the same path
  twice.
  Red when: it echoes its argument, as the arm's left side does at the base.
  fixture: a volume with 8.3 names on, which node d's C: is and its D: is not.

## 7. Gates

`pre-push self-test` · `pre-push bar self-test` · `push-main self-test` · `lexicon naming predicates` · `python resolver (behaviour + inline parity + idiom ban)` · `recall floor` · `recall floor arms` · `memory hygiene`

New arm: .githooks/pre-push.test.sh · covers AC1 · `presets.py` dropped from the derived list · none

The suite is slow and held. Its run at the close is owed, and starts only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · §4 · §7 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-5-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-5-deviation-9` (additive): Files touched gains the `shell-role` ledger and
  the widen record of the suite's row, and §7 the two legs the ledger's path trips. No scope item or criterion
  moves.

## 10. Reuse audit

No existing seam fits outside the suite. A search of `tools/`, `skills/` and `.githooks/` for the copied
file names found the same hand-written list in seven other files and no helper that owns it. Inside the
suite the seams extended are `FX_INPUTS`, `build_ir_fixture`, `check_knob_classes` and the comment that
classifies each inert knob. The build has no scout record to cite.

Recall terms used: "why do test fixtures that copy the policy kit break when policy.py gains an import"
--terms "fixture policy.py budgets.py presets.py import copy suite held self-test pre-push push-main
receipt gov-first"
