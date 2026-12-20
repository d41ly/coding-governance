# TOOL-dEarlyVerdict-6 — the lexicon grades staged build instruments at commit, so a new verb offender under a build's `build/` is refused when it is committed

**Status:** CLOSED · rev-2 · 2026-12-14 · node d · Tier-2 · base 527e0c25 · streams tooling · order 6

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-1-spec-returns.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-build-TOOL-dEarlyVerdict-6-1-acceptance-ledger.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-6-1-acceptance-ledger.md) | log | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-10.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-10.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-8.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-8.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-9.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-9.md) | deviation | — |
| [2026-12-14-build-TOOL-dEarlyVerdict-6-red-fix-2.md](../build/2026-12-14-build-TOOL-dEarlyVerdict-6-red-fix-2.md) | red-fix | — |
| [2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-1-runlog-306138f5.md) | log | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 TOOL-dEarlyVerdict-10 |
| [2026-12-20-build-TOOL-dEarlyVerdict-6-red-fix-6.md](../build/2026-12-20-build-TOOL-dEarlyVerdict-6-red-fix-6.md) | red-fix | — |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-1-brief.md) | research | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |
| [2026-12-14-prompt-TOOL-dEarlyVerdict-6-fold.md](../prompts/2026-12-14-prompt-TOOL-dEarlyVerdict-6-fold.md) | research | — |
| [2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md](../reviews/2026-12-14-review-TOOL-dEarlyVerdict-1-diff-review-round1.md) | diff-review | TOOL-dEarlyVerdict-1 TOOL-dEarlyVerdict-2 TOOL-dEarlyVerdict-3 TOOL-dEarlyVerdict-4 TOOL-dEarlyVerdict-5 TOOL-dEarlyVerdict-7 TOOL-dEarlyVerdict-8 |

<!-- /gen:spec-records -->

## 1. Goal

A commit that stages a `.py` or `.sh` file under `memory/builds/*/build/` adding a function whose
leading verb the lexicon refuses, or a type with a banned suffix, is refused at that commit, naming
the name and the rename the canon offers. In dFreeFlow a saved replay program added five verb
offenders that only the bar's `lexicon naming predicates` leg saw, and they were renamed after the
program had run (commit 103e3e831).

## 2. Scope (IN)

- **S1** — One staged mode of `tools/lexicon/lexicon.py`, `--staged -- <path>...`, run by one new
  function, `check_staged_names(root, paths)`: for each named path, the definitions its index blob
  holds that its HEAD blob does not, each graded by the bar's P1 verb predicate and P2 suffix
  predicate against this tree's `.lexicon.conf` and the kit's waiver files. Exit 0 clean, 1 on an
  offender, 2 on a refusal. Observed by AC1, AC2, AC3 and AC6.
- **S2** — A staged rename is graded against its source: `read_rename_sources(root)` pairs each staged
  destination with its source from one `git diff --cached -M` read, so a moved instrument adds no
  definition. Observed by AC3.
- **S3** — A block in `.githooks/pre-commit` that runs S1 only when the staged set holds an added or
  modified `.py` or `.sh` under `memory/builds/*/build/`, selected by a shell test on the hook's one
  staged read before any python starts, and passes exactly those paths. Observed by AC4.
- **S4** — Arms in `tools/lexicon/selftest.py` and `.githooks/pre-commit.test.sh`, §7's `New arm:`
  lines. Observed by AC1 and AC4, and by the arms at the close.
- **S5** — The added wall time measured and recorded. Observed by AC5.
- **S6** — The docs: `tools/lexicon/README.md`, the usage block `main` prints, and the commit-checks
  help page state the mode, its population and what it does not check. Observed by AC7.

## 3. Non-goals (OUT)

- No change to what the bar's `lexicon naming predicates` leg grades, to `VERB_OFFENDER_PIN`, or to
  any `CELLS` or `PINS` row. The 167 instrument offenders (DERIVED, §4) the pin counts stay counted.
- No reader of the policy key `lexicon.at-commit`. Its catalogue row declares `refuse`, `warn` and
  `off` with no reader today (`tools/policy/catalogue.toml@51160741:440`); the reader, and the commit
  arm over every staged path, are TOOL-dMindYourWords-9's S5 and S6, a DEFERRED unit. This arm refuses
  under every value, so a repository whose preset sets `warn` is refused here for build instruments.
- No grading of `.js` instruments or of any path outside `memory/builds/*/build/`.
- No naming-convention (`conv`) or `vocab` cell grading at commit, and no `--offenders` key change.
- No merge-commit special case: a merge staging an instrument is graded like any commit.
- No kit version constant moves: the lander mints each kit's bump.

### Edges

none

## 4. Design

### What grades an instrument today

The lexicon's corpus is every tracked file less gov's installed kit files
(`tools/lexicon/lexicon.py#tracked_files`), so a build instrument is graded at the bar like product
code: its P1 offenders count into the scalar `VERB_OFFENDER_PIN`, an equality pin
(`.lexicon.conf@0042a99b:494`). Nothing grades a name at commit: the leg is a pass leg and a bar leg,
and the hook has no lexicon block (`.githooks/pre-commit@2f5585c7:216-340`). The pin's history at
`.lexicon.conf` records instrument offenders absorbed again and again, dClosedLoop's design-build
instruments among them, because a record of a program that ran is kept at the bytes that ran.

The extractors already read a staged blob: `read_defs_at(root, "index", paths, ...)` lists the index's
stage-0 entries and parses each blob once (`tools/lexicon/extract_code.py#read_defs_at`), imported by
name into `lexicon.py`. The P1 predicate is `leading_verb(name) not in verbs` and its DEBT text comes
from `read_debt_gloss` and `render_swapped_name`; P2 is a type name ending with a `BANNED_SUFFIXES`
word (`tools/lexicon/lexicon.py#measure_pass`). The verb waivers are `load_waivers(kit, "verb")`,
keyed on the matched text (`tools/lexicon/lexicon.py#load_waivers`).

### The probe that chose the population

`python tools/lexicon/lexicon.py --offenders` at the base prints 1448 `verb` keys (DERIVED, 2026-12-14),
equal to `VERB_OFFENDER_PIN`. Of them, 167 (DERIVED, the same output filtered by the glob) sit in
`.py` or `.sh` files under `memory/builds/*/build/`. The bar grades build instruments today, so grading
them at commit changes when the verdict lands and not what it accepts. §8 F1 records the choice.

### The staged mode

`main` accepts `--staged` followed by `--` and one or more paths; anything else after `--staged` is
the usage refusal, exit 2. `check_staged_names(root, paths)`:

1. Reads `.lexicon.conf` as `run` does; absent, it prints the `NOT ADOPTED` line and exits 0; a
   `ConfError` is printed and exits 1, as `run`'s.
2. Builds the armed map from `langs(conf)`, the resolved pattern sets from
   `resolve_pattern_sets(conf)`, the verbs from `conf["VERBS"]`, the banned suffixes, the canon form
   index, and the verb and suffix waivers.
3. Reads `read_rename_sources(root)`: one `git diff --cached -M --name-status -z`, every `R<score>`
   entry mapped destination to source.
4. Reads `read_defs_at(root, "index", set(paths), ...)` and `read_defs_at(root, "HEAD", set(paths) |
   sources, ...)`. `None` from the index read is a refusal, exit 2. An unborn HEAD, where `git rev-parse
   --verify -q HEAD` fails, reads as holding no definition.
5. For each path, in the order given: a path whose extension `.lexicon.conf` does not arm prints
   `lexicon: staged · <path> · .<ext> is not armed in .lexicon.conf`, because `read_defs_at` drops
   every such path and would otherwise read it as absent; a path the index does not hold prints
   `lexicon: staged · <path> · not in the index`; otherwise the added functions are the index blob's
   function names less those of the HEAD blob at its rename source or its own path, and likewise the
   added types.
6. Each added function whose `leading_verb` is non-empty, outside the verbs and not a verb waiver is a
   P1 offender, and each added type ending with a banned suffix and not a suffix waiver is a P2
   offender. Each prints `lexicon: staged · <path>:<line> · <name> · <detail>`. A P1 detail is
   `render_verb_detail`'s text, the bar's exactly, DEBT rename included. An UNRULED offender's tail is
   `render_unruled_tail` with no census, so it omits the `<n> definition(s) corpus-wide lead with it`
   clause the bar's line carries: `measure_pass` counts that census over the whole corpus, which the
   staged mode does not read.
7. Prints `lexicon: staged · <n> path(s) · <a> definition(s) added · <k> offender(s)` and exits 1 when
   `k` is above zero.

Names are compared as a set per path, so a definition moved within a file, or renamed to a declared
verb, adds nothing.

### The hook block

The loop over `st_list` gains one case: an added or modified `memory/builds/*/build/*.py` or
`memory/builds/*/build/*.sh` is appended to the array `st_instruments`, declared empty above the loop.
Below the red-fix join block and above the derived legs:

```bash
if [ "${#st_instruments[@]}" -gt 0 ]; then
  if g=$(resolve_kit_gate lexicon lexicon.py); then
    if ! resolve_hook_python; then
      echo "pre-commit: lexicon staged leg SKIPPED — no tracked python resolver, or no usable launcher, to run $g."
    elif ! with_hook_index "$py" "$g" --staged -- "${st_instruments[@]}"; then
      rc=1
    fi
  else
    print_kit_miss "lexicon staged" lexicon lexicon.py
  fi
fi
```

The paths go after `--`, so a path opening with a dash is never an option. A commit staging no such
path runs one shell `case` per staged name and no process, and the selector adds no git spawn and no
site to the gate-lint spawn-idiom or substitution-fed-loop populations. The glob is spelled once, in
the hook; the mode grades whatever paths it is given.

### What it does not check

- Definitions in a file it was not given, a `.js` instrument among them.
- A path only a temporary index stages under `git commit -a` or `git commit <path>`: the selector reads
  the real index, as the memory hygiene leg's does. A new instrument is staged by `git add`, so it is in
  the real index.
- A name a non-ASCII path's C-quoting hides from the selector's glob.
- `conv` and `vocab` cells, `lexicon.at-commit`, the pin's equality, and a definition the commit
  removes.
- Whether an instrument's offender should be renamed rather than committed with `--no-verify` as it
  ran; that choice stays the author's, and the bar's pin still counts a bypassed one.

### Inventory

| Minted | Kind | Graded by |
|---|---|---|
| `check_staged_names` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `read_rename_sources` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `render_verb_detail` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `render_unruled_tail` | `py.function` | lexicon, answered OK on 2026-12-14 |
| `--staged` | lexicon CLI mode | `main`'s mode test |
| `st_instruments` | hook array | none declared |

`render_verb_detail` and `render_unruled_tail` hold the P1 refusal text once: `measure_pass` and
`check_staged_names` both call them, so the bar's text is byte-identical to what it was and the staged
mode copies none of it.

`check_staged_names` is the name TOOL-dMindYourWords-9 S5 gives its commit arm, so that unit widens
this function's population and adds its policy read rather than minting a second one.

### Files touched (estimate)

- `tools/lexicon/lexicon.py` — the mode, the four functions of the Inventory, `main`'s mode list and
  usage block.
- `tools/lexicon/selftest.py` — the staged arm.
- `tools/lexicon/README.md` — the mode and its population.
- `.githooks/pre-commit` — the array, the case and the block.
- `.githooks/pre-commit.test.sh` — the selection arm.
- `help/commit-checks.md` — this unit's section; created by this unit if no earlier unit of this
  build created it, with its line in `help/README.md`.
- `help/README.md`

### Rollout

The block adds code lines to `.githooks/pre-commit`, whose `shell-role` row is shrink-only and graded
only at the bar; this pass writes no widen record, and the build's close admits the grown row once.

### Alternatives rejected

- (b) A declared cell for recorded instruments: §8 F1.
- A `precommit` argv on the lexicon leg's manifest row: runs python on every commit through the
  run-gates kit, a sibling session's file, and grades the whole corpus.
- Reading the staged set inside the mode with its own glob: a second spelling of the population beside
  the hook's selector.

## 5. Production-readiness checklist

- security — reads the index, HEAD and the declaration; writes nothing. Paths arrive after `--`.
- perf / scale — one python start, one conf read, one rename read and two batched definition reads,
  only on a commit staging an instrument. A probe of the import, the conf and both reads over one
  instrument took 0.21 s (PINNED, 2026-12-14, at the base).
- error / empty / loading states — no `.lexicon.conf`: `NOT ADOPTED`, exit 0. A path not in the index:
  one line. An unborn HEAD: every definition is added. No kit or launcher: an announced skip.
- observability — each offender names its path, line, name and the canon's rename; one summary line.
- risks — an author may bypass with `--no-verify` to keep an instrument at the bytes that ran; the bar
  still counts it, as today.
- testing — the staged arm in `tools/lexicon/selftest.py` and the hook selection arm, §7.
- migration — none.
- user docs — `tools/lexicon/README.md` and `help/commit-checks.md`.

## 6. Acceptance criteria

The probes run from a scratch clone of the unit's commit, `<probe>` a new file `zz-probe.py` added
and staged under the build folder `memory/builds/dEarlyVerdict/build/`.

- **AC1** — When `<probe>` holds `def frobnicate_rows(): pass` and `python tools/lexicon/lexicon.py
  --staged -- <probe>` runs, it exits 1 and names `frobnicate_rows` with its line.
  Red when: the mode grades the worktree or HEAD rather than the index, or reads no definition.
- **AC2** — When `<probe>` is restaged holding `def read_rows(): pass` and the same command runs, it
  exits 0 and its summary line reads `1 definition(s) added · 0 offender(s)`.
  Red when: a declared verb is refused.
- **AC3** — When an unrelated comment line is appended to
  `memory/builds/dWitnessedBar/build/2026-11-22-build-TOOL-dWitnessedBar-1-replay.py` and staged, and
  then when that file is moved by `git mv` under another name in the same folder, `python
  tools/lexicon/lexicon.py --staged -- <its staged path>` exits 0 each time, though the file holds
  offenders the pin counts.
  Red when: an existing offender, or a renamed file's offenders, read as added.
  fixture: the replay program's 11 offender keys are DERIVED from `--offenders` at the base.
- **AC4** — When, in a scratch repository holding `.githooks/pre-commit`, a tracked resolver
  `tools/lib/resolve-python.sh` and a stub `tools/lexicon/lexicon.py` printing its argv, a commit
  stages `<probe>`, the output names `--staged -- memory/builds/` and the probe; a commit staging only
  a `.md` under the same folder prints no stub line.
  Red when: the block is absent, as at the base, or it starts the stub on an unrelated commit.
  fixture: the scratch repository the branch-guard suite's new arm builds; the tree holds none.
- **AC5** — When `time python tools/lexicon/lexicon.py --staged -- <probe>` runs with AC2's probe, its
  real time is under one second, and the unit's acceptance ledger records the measured value on this
  criterion's line.
  Red when: the mode's wall time reaches one second.
  figure: the bound is the brief's, PINNED; the measured time is DERIVED at observation.
- **AC6** — When `<probe>` holds the blob `git show
  cb7b7019c:memory/builds/dFreeFlow/build/2026-12-14-build-TOOL-dFreeFlow-1-replay.py` prints and the
  same command runs, it exits 1 naming `git`, `commits`, `remap_text`, `remap` and `one`.
  Red when: dFreeFlow's five offenders pass at commit.
- **AC7** — When `git grep -n -e '--staged' -- tools/lexicon/README.md` runs, it prints at least one
  line, where the base prints none; `git grep -n 'lexicon' -- help/` prints a line of the
  commit-checks page under `help/`; and `python tools/lexicon/lexicon.py --help` exits 2 with a usage
  block naming `--staged`.
  Red when: a page or the usage block does not state the mode.

## 7. Gates

`memory hygiene` · `spec tokens (a spec's own names resolve)` · `lexicon naming predicates` · `lexicon selftest` · `branch-guard self-test` · `drift-audit selftest` · `codebase-map kit selftest` · `playbook render selftest` · `docs`

`lexicon selftest` holds the staged arm and is a slow suite: it runs only on the owner's typed opt-in,
and its arm is observed RED by AC1's direct probe at the base, where `--staged` is the usage refusal.
`branch-guard self-test` holds the hook arm and runs directly at the close. `drift-audit selftest`,
`codebase-map kit selftest` and `playbook render selftest` are the legs whose guards name
`tools/lexicon/lexicon.py`; each is a self-test leg run outside any pass, the slow ones only on the
owner's typed opt-in.

New arm: tools/lexicon/selftest.py · covers AC1 AC2 AC3 · a scratch repository staging a new instrument with an offender, then with a declared verb, then an edit and a move of a file holding offenders; red on the base, where `--staged` is no mode · none
New arm: .githooks/pre-commit.test.sh · covers AC4 · a stub lexicon.py printing its argv, one commit staging a build instrument and one staging a `.md` in the same folder; red on the base, where the hook has no such block · none

## 8. Open questions

- **F1** — Which population does the commit-time lexicon read for build instruments?
  (a) The staged `.py` and `.sh` files under `memory/builds/*/build/`, graded at commit by the bar's own
  predicates: the work order's arm, and the probe in §4 shows the bar already grades them, so only the
  time of the verdict moves. (b) A declared cell of their own: moves the 167 (DERIVED, §4) instrument
  offenders out of `VERB_OFFENDER_PIN`, which changes what the bar accepts, against the build's
  non-goal; needs a path selector the declaration grammar lacks, its kinds being `prefix`,
  `decorator` and `returns` (`tools/lexicon/lexicon_conf.py#SELECTOR_KINDS`), the work the
  declaration's own comment hands to TOOL-aSurfacedLexicon-23; and refuses nothing at commit, so it
  fails the work order's arm. (b) is vetoed by M3's first veto. Recommendation: (a).
  RESOLVED (agent, 2026-12-14, delegated): (a), the staged instruments graded at commit.
  options: (a) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-14 · initial draft from the work order
  `2026-12-14-prompt-TOOL-dEarlyVerdict-1-6-spec-writer`, grounded at `527e0c25`.
- rev-2 · 2026-12-14 · §4 Inventory · folds `2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-10`
  (additive): the P1 detail text moves into `render_verb_detail` and `render_unruled_tail`, which
  `measure_pass` and `check_staged_names` both call; the bar's text is byte-identical.
- rev-2 · 2026-12-14 · §4 The staged mode · S1 · folds
  `2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-8` (additive): step 5 names a given path whose
  extension `.lexicon.conf` does not arm, and only a path the index lacks prints not in the index.
- rev-2 · 2026-12-14 · §4 The staged mode · S1 · folds
  `2026-12-14-build-TOOL-dEarlyVerdict-6-deviation-9` (editorial): step 6's UNRULED tail omits the
  corpus-wide site census the bar's line carries; the DEBT detail is the bar's text exactly.

## 10. Reuse audit

The seams are `tools/lexicon/extract_code.py#read_defs_at`, whose `index` state reads staged blobs and
which TOOL-dTotalRecall-13 generalised for this use, the P1 and P2 predicates and their DEBT text in
`tools/lexicon/lexicon.py#measure_pass`, read through `read_debt_gloss` and `render_swapped_name`,
`tools/lexicon/lexicon.py#load_waivers`, and the hook's one staged read with `resolve_kit_gate`,
`resolve_hook_python` and `with_hook_index`. `python tools/codebase-map/reuse_lookup.py "grade staged
function names against the verb table at commit"` ranked commit writers and `read_commits`, and no
staged name grader; the drift signal `build_lexicon_marginal_offense_rate` grades added names between
two shas through the same reader and is report-only. The recall query found TOOL-dMindYourWords-9,
whose DEFERRED S5 designs the full commit arm and names `check_staged_names`, and its reuse scout
naming `read_defs_at(root, "index", paths)` as the commit check's seam.

Recall terms used, through `python tools/memory-recall/query.py "how are build instruments under a build folder graded by the lexicon" --terms "lexicon VERB_OFFENDER_PIN build instruments offenders staged commit arm at-commit read_defs_at index verbs"`:
lexicon VERB_OFFENDER_PIN build instruments offenders staged commit arm at-commit read_defs_at index verbs
