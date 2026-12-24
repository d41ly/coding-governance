# TOOL-dFurnishedOrders-25 — the retired-argument upgrade steps scan an adopter's executable call sites only, never its records or its markdown, so `up` and `witness` pass on a tree whose history quotes the retired command

**Status:** CLOSED · rev-3 · 2026-12-22 · node d · Tier-2 · base 5ff43572 · streams tooling · order 5 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-25-deviation-251.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-25-deviation-251.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-1-acceptance-ledger.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-1-acceptance-ledger.md) | journal | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-649.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-649.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-650.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-650.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-651.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-651.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-652.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-652.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-653.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-653.md) | deviation | — |
| [2026-12-22-build-TOOL-dFurnishedOrders-25-red-fix-6.md](../build/2026-12-22-build-TOOL-dFurnishedOrders-25-red-fix-6.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-12-24-build-TOOL-dFurnishedOrders-25-deviation-909.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-25-deviation-909.md) | deviation | — |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-25-1-prompt-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-25-1-prompt-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-25-2-spec-writer.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-25-2-spec-writer.md) | log | — |
| [2026-12-22-prompt-TOOL-dFurnishedOrders-25-fold.md](../prompts/2026-12-22-prompt-TOOL-dFurnishedOrders-25-fold.md) | research | — |
| [2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md](../reviews/2026-10-26-review-TOOL-dFurnishedOrders-22-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-48 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The round-1 spec audit of the 20 unit specs
(`memory/builds/dFurnishedOrders/reviews/2026-10-26-review-TOOL-dFurnishedOrders-1-spec-audit-round1.md`)
confirmed finding **id 50 at HIGH**, report item **H3**. No other id shares it.

`TOOL-dFurnishedOrders-4` §4 "The upgrade steps" has `witness` and `up` of
`unattended/retire-pass-checklist` and `review-harness/retire-prebuild` scan every tracked file of the
target outside its installed kit files, and `up` exits 1 listing each hit. Records are not excluded.
On this repository `git grep -l 'for-diff HEAD~1..HEAD' | grep -v '^tools/'` prints 127 files, every
one a markdown record, most under `memory/builds/` (measured at `5ff43572`; PINNED). A frozen record
may not be edited, so gov's own update walk, and any adopter's with a records tree, stops on hits
nobody may clear: `up` can never pass.

This unit bounds the scan to executable call sites, matched on the argument key rather than on prose,
and states the population it reads. It repairs `TOOL-dFurnishedOrders-4` and builds one step after it
(order 5).

## 2. Scope (IN)

- **S1** — The population. `derive_call_sites(target, memory_root)` in
  `tools/govkit/steps/retired_dispatch_args.py` (`TOOL-dFurnishedOrders-4` S7's program) returns the
  call sites, the count of tracked files, and the counts the memory-root and markdown subtractions
  took, in that order. The call sites are the target's tracked files, `git ls-files` run in the target,
  less its installed kit files as unit 4 already excludes them, less every path under
  `<memory_root>/`, and less every `*.md` file. `scan_retired_args`, which held the listing in unit 4,
  takes the call sites instead, so the tree is listed once. Observed by AC1 and AC4.
- **S2** — The key hit. A file of the population is a call site when its text names
  `unattended-unit.js`, and it hits for a key the step names when it spells that key as an object key,
  `(^|[^A-Za-z0-9_$])["']?<key>["']?\s*:`, so a comment or a sentence naming the key is no hit.
  Observed by AC2.
- **S3** — The command hit, for `checklist` only: a file of the population spelling
  `gotchas.py --for-diff HEAD~1..HEAD`, the per-pass command unit 4 S6 takes out of the method's text. Observed by AC3.
- **S4** — The memory root. The program reads `MEMORY_ROOT` from the target's `.memory-tree.conf`
  through the memory-tree kit's own conf parser, `tools/memory-tree/tree_lib.py#parse_conf`. It loads
  that module by path under the private module name `gov_tree_lib`, from the directory
  `tools/govkit/upgrade_steps.py#resolve_kit_dir` answers for gov's own memory-tree kit, since a file
  under `tools/` may not spell another kit's path. An absent conf or key reads `memory`. A value that is
  absolute or carries a `..` segment refuses the step at exit 1 naming the key, before any scan.
  Observed by AC4.
- **S5** — The step says what it read. `witness` and `up` print one line,
  `retired_dispatch_args: scanned <n> call site(s) of <t> tracked file(s); excluded <m> under
  <memory_root>/ and <k> markdown`, before any hit, so a run that scanned nothing is visible as such.
  `<t>`, `<m>` and `<k>` are the counts `derive_call_sites` returns (S1), and `<n>` is how many call
  sites it returns.
  `up` still writes nothing and exits 1 listing each hit with its remedy; `down` is unchanged.
  Observed by AC1 and AC5.

## 3. Non-goals (OUT)

- The step rows, their ids and `down`: `TOOL-dFurnishedOrders-4` S7, unchanged.
- An adopter's own prose that tells a reader to run the per-pass command, in a markdown guide or a
  Skill it authored: an update cannot tell an instruction from a quotation in prose, and S1 leaves
  every `*.md` file out. §4 "What it does not check" names it.
- The upgrade-step reader and the walk: TOOL-dSafePassage-1's `upgrade_steps.py`.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-4` — `retired_dispatch_args.py` and the two `[[upgrade]]` rows whose `witness` and `up` scan S1 to S5 bound (id 50)
- **hands-off** `TOOL-dFurnishedOrders-35` — `derive_call_sites`'s kit-file subtraction on a target with no receipt and on gov's own kit source, and AC5, which unit 35 replaces with a criterion run on this repository (id 10 of the second audit)
- **hands-off** `TOOL-dFurnishedOrders-36` — the kits' own suites, which unit 36 drops from the population on every target (id 25 of the second audit)
- **hands-off** `TOOL-dFurnishedOrders-37` — S2's key regex, S4's `MEMORY_ROOT` read and S1's file read, which unit 37 S5 to S9, S23, S29 and S34 settle (ids 11, 34, 12, 36, 18, 35, 8, 19 of the second audit)

## 4. Design

### The population

```
git ls-files                      every tracked file of the target
  - installed kit files           as TOOL-dFurnishedOrders-4 §4 already excludes them
  - <MEMORY_ROOT>/**              frozen records and the live ones alike: no record is a call site
  - *.md                          prose quotes a command; it never passes an argument
  = the population
key hit      a population file naming unattended-unit.js and spelling <key> as an object key
command hit  (checklist) a population file spelling gotchas.py --for-diff HEAD~1..HEAD
```

On this repository the 127 files of §1 all fall under the second and third subtractions; the
population that names `unattended-unit.js` outside `tools/` is one rendered file, `.claude/roles.json`,
which spells neither key (measured at `5ff43572`; PINNED).

### What it does not check

- A call site in a file the target leaves untracked: the walk updates tracked trees.
- A retired key passed through a variable whose name differs, `args[k]` with `k = 'prebuild'`: the
  key pattern reads spellings, not values.
- An adopter's markdown that instructs a run to use the per-pass command (§3).

### Inventory

Minted: `derive_call_sites`, asked of `python tools/lexicon/lexicon.py --suggest derive_call_sites --as
py.function`, which answered OK; the private module name `gov_tree_lib`; the scan line of S5.

### Migration

None: the steps have never run, since unit 4 lands them in the same build.

### Rollout

Live at landing, beside unit 4's step rows.

### Files touched (estimate)

- `tools/govkit/steps/retired_dispatch_args.py`
- `tools/govkit/selftest.py`
- the unit's own records, in the pass commit: its acceptance ledger and its deviation records under
  `memory/builds/dFurnishedOrders/build/`, and this spec's status header

### Alternatives rejected

- **Waive the 127 records in a list.** A list typed beside the tree it describes grows with every
  build that quotes the command, and an adopter would need its own.
- **Exclude `memory/` by literal.** An adopter's `MEMORY_ROOT` may be another directory; S4 reads it.
- **Scan only files whose extension is a source kind.** A record under the memory root can be a
  `.py` probe or a `.json` capture, and S1's memory subtraction is what keeps every record out.

## 5. Production-readiness checklist

- security — the program reads the target and writes nothing; a `MEMORY_ROOT` that leaves the target
  refuses (S4), so the subtraction cannot be aimed outside it.
- perf / scale — one `git ls-files` and one read per population file; records, the bulk of a mature
  tree, are never opened.
- error / empty / loading states — S5's line names an empty population; a refused conf names its key.
- observability — S5's counts on every `witness` and `up`.
- risks — an adopter that drives the unit harness from a markdown-embedded script is not scanned
  (§4); the walk still renders the kit's own files, so only the adopter's copy is missed.
- testing — AC1 to AC5 by fixtures a pass builds; the arm of §7 at the close.
- migration — none.
- user docs — none: the step's printed line and remedy are what the update walk shows.

## 6. Acceptance criteria

- **AC1** — When `python retired_dispatch_args.py witness <target> checklist` runs over a scratch
  target holding, under its `memory/builds/` folder, a prompt record `p.md` quoting
  `gotchas.py --for-diff HEAD~1..HEAD` and a probe `probe.py` that names `unattended-unit.js` and
  spells `checklist:`, and at its root a `notes.md` quoting the same command, it exits 0 and its scan line reads `excluded 2 under
  memory/ and 1 markdown`, the memory subtraction counted first.
  Red when: a frozen record stops the walk.
  fixture: a scratch target repository under `%TEMP%`, built by the pass.
- **AC2** — When the AC1 target gains a `run-unit.js` under `scripts/` naming `unattended-unit.js` and
  passing `checklist: 'x'`, `witness` exits 1 naming that file, and `up` exits 1 listing it with its
  remedy; a comment line `// checklist was retired` in the same file alone is no hit; once the key is
  removed, both exit 0.
  Red when: an adopter's live call site still passing the key is not named.
- **AC3** — When the AC1 target gains a `ci.sh` under `scripts/` spelling `gotchas.py --for-diff HEAD~1..HEAD`,
  `witness <target> checklist` exits 1 naming it and `witness <target> prebuild` exits 0.
  Red when: the per-pass command in an adopter's script goes unseen, or hits the wrong step.
- **AC4** — When the AC1 target's `.memory-tree.conf` sets `MEMORY_ROOT=records` and its records move
  under `records/`, `witness` exits 0; with a `MEMORY_ROOT` whose first segment is `..` it exits 1
  naming `MEMORY_ROOT` and scans nothing.
  Red when: the subtraction is a `memory/` literal, or follows a root out of the target.
- **AC5** — When `python retired_dispatch_args.py witness . checklist` runs over this repository, its
  scan line's count excluded under `memory/` is at least 1 and no hit it prints is a path under
  `memory/` or a `*.md` file.
  Red when: gov's own update walk stops on its records.
  figure: the counts are DERIVED at observation time.

## 7. Gates

`govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)`

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 AC4 · a target with quoting records, a live call site, a script spelling the command and a moved memory root, staged by dropping S1's memory and markdown subtractions · none

## 8. Open questions

- **F1 — Which files may hold a call site?** Options: (a) tracked files less kit files, the memory
  root and markdown, a key hit needing `unattended-unit.js` named in the file; (b) source extensions
  only; (c) the unit-4 scan with a waiver list. (b) admits a record that is a `.py` probe; (c) grows
  with every build. RESOLVED (agent, 2026-10-26, delegated): (a), rung 3, the skeptic-judged fix in the
  report. widens: none · relaxes: none
- **F2 — How is `MEMORY_ROOT` read?** Options: (a) the memory-tree kit's `parse_conf`, loaded by file
  as govkit loads `check-arms.py`; (b) a fifth inline reader beside
  `tools/policy/check_policy.py#read_memory_root` and
  `tools/runlog/runlog_lib.py#resolve_memory_root`. (b) copies a conf rule a third time over. RESOLVED (agent, 2026-10-26,
  delegated): (a), rung 3, reuse of the seam M5 found. widens: none · relaxes: none
- **F3 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent, 2026-10-26,
  delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent `TOOL-dBoundRoles-39`
  §8 F1 records. widens: none · relaxes: none
- **F4 — The units this one extends are unbuilt.** `TOOL-dFurnishedOrders-4` S7 and TOOL-dSafePassage-1's
  reader are specced and unbuilt at `5ff43572`. RESOLVED (agent, 2026-10-26, delegated): the build run
  re-grounds on each at the pass and stops this unit if a named section is still absent then, rung 1,
  the brief's rule for unbuilt parents. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-26 · initial draft, promoted from the round-1 spec audit of the 20 unit specs, id 50
  (HIGH, item H3).
- rev-2 · 2026-10-26 · §3 · hands-off edges to units 35, 36 and 37 (ids 10, 25, 11, 34, 12, 36, 18,
  35, 8 and 19 of the second audit).
- rev-3 · 2026-12-22 · §2 S1 S4 S5, §4 Files touched, §7, §8 F2, §10 · folds five deviation records of the
  built unit: `2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-649` (`parse_conf` cited by symbol),
  `2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-650` (the memory-tree kit found through
  `resolve_kit_dir`), `2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-651` (`derive_call_sites`
  returns its counts, and `scan_retired_args` takes the call sites),
  `2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-652` (F2's two inline readers cited by symbol) and
  `2026-12-22-build-TOOL-dFurnishedOrders-25-deviation-653` (the unit's own records among the files
  touched, whose folder trips the leg `recall floor`, which the leg line gains).

## 10. Reuse audit

The seams extended: `TOOL-dFurnishedOrders-4` S7's `retired_dispatch_args.py`, and the memory-tree
kit's `tools/memory-tree/tree_lib.py#parse_conf`, the conf reader every memory-tree check shares, found
through `tools/govkit/upgrade_steps.py#resolve_kit_dir` as the sibling steps find their kits. `python
tools/codebase-map/reuse_lookup.py "scan an adopter's tracked call sites for a retired workflow
argument, excluding records"` ranked `tracked` (`tools/govkit/govkit.py`), `records`
(`tools/memory-tree/gotchas.py`) and `scan`, none a call-site scan, so no existing seam fits beyond the
two named. The recall probe returned TOOL-dSafePassage-1 and the audit's H3 text, neither disagreeing
with source.

Recall terms used: `python tools/memory-recall/query.py "why must an upgrade step witness skip frozen
records" --terms "upgrade step witness up retired key records frozen memory builds scan call sites"`
