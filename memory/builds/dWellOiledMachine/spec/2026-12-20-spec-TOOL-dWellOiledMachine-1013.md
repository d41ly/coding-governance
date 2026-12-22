# TOOL-dWellOiledMachine-1013 — the last reds of the gate sweep over all 170 built units, and one mirror read that drops a key

**Status:** CLOSED · rev-1 · 2026-12-20 · node a · Tier-2 · base 6cefec6c214bf420074215d2312632a731deeda4 · streams tooling · order 105 · advances TOOL-dWellOiledMachine-62
**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-06-build-TOOL-dWellOiledMachine-1013-acceptance-ledger.md](../build/2026-12-06-build-TOOL-dWellOiledMachine-1013-acceptance-ledger.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-deviation-1650.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-deviation-1650.md) | deviation | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-seen-red.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-seen-red.md) | journal | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-92.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-92.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-93.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-93.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-94.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-94.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-95.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-95.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-96.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-96.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-97.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-97.md) | widen | — |
| [2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-98.md](../build/2026-12-20-build-TOOL-dWellOiledMachine-1013-widen-98.md) | widen | — |
| [2026-12-20-prompt-TOOL-dWellOiledMachine-1013-adopt-brief.md](../prompts/2026-12-20-prompt-TOOL-dWellOiledMachine-1013-adopt-brief.md) | journal | — |

<!-- /gen:spec-records -->

## 1. Goal

The non-suite legs ran over the run branch with every unit built. Eleven were red because an earlier unit
of this build moved something and left a declaration, a row or a name behind. This unit repairs ten at
their own sites, and the eleventh as far as the tree can: the push boundary half of 'routed commits' stays
the owner's. It also repairs one read that answers a record without its origin.

## 2. Scope (IN)

- **S1** — `tools/loop/budget.py` carries the Python opt-in block, copied byte for byte from
  `tools/lib/suite_grant.py`. The `--selftest` branch of `main` calls it first, then clears `CLAUDECODE`
  from its environment. Observed by AC1.
- **S2** — `tools/govkit/govkit.py#DESCRIPTOR_KEYS` names a reader for `toolchain` at the top level, for
  `node` in the `toolchain` table, and for `terminal` in the `command` table. Observed by AC2.
- **S3** — `tools/govkit/registry.toml` gains two `[[retired]]` rows, as §4 "The two retired rows" states,
  and `memory/project/landed-steps.txt` a row for each id. Observed by AC3.
  **Readers:** by name: `tools/govkit/step_gate.py` and `tools/govkit/upgrade_steps.py`, which read every such
  row, and `tools/govkit/steps/unattended_dissolve.py`, which builds the old hook paths from its `HOOKS` ·
  by value: NO VALUE READERS, because a surface is only compared with a member that vanished.
- **S4** — The worktree-root command in `help/runtime.md` is marked as not run, with its reason. The
  renderer's `[[usage]]` row in `tools/govkit/usage.toml` declares `--target=`, `--answers=` and `--user=`,
  and the one anchor of that row, in `help/concepts/instruction-layer.md`, takes the new fingerprint.
  Observed by AC4.
- **S5** — In `tools/run-gates/selftest-budgets.txt` the row 'loop definition fixtures' says `plants=63`
  and the row 'loop position fixtures' says `plants=49`, each budget scaled by its plants. Observed by AC5.
- **S6** — `tools/memory-tree/record_find.py#read_section` returns `origin` for a record only the mirror
  holds, read by `read_record_origin` from that record's text. Observed by AC6.
- **S7** — The route-refusal probe of `tools/roles/adopt-roles.test.sh` takes the loop kit's directory name
  from the tuple it already copies kits by, and joins no quoted kit name to a file. Observed by AC7.
- **S8** — `memory/project/method-carriers.txt` declares `tools/workflows/instructions.toml`, by the widen
  door. Observed by AC8.
- **S9** — Spec `PLAY-dConvergedCharter-8`, DEFERRED, names `tools/runtime/gate-guard.test.sh` in its S3
  readers. This spec's own pass made that edit, so the builder writes nothing for it. Observed by AC9.
- **S10** — `ROUTED_COMMIT_WAIVED` in `.memory-tree.conf` gains the three commits of §4 "The three
  commits", with a comment in its neighbours' form. `memory/guides/SESSION-KICKOFF.md` watches that file,
  so its `last-audit` line is re-stamped in the same commit. Observed by AC10.
- **S11** — `GOV_WIRING_HOOKS` in `tools/check-wiring.sh` names `prepare-commit-msg`, the hook unit 33
  added. Observed by AC11.

## 3. Non-goals (OUT)

- No edit to any CLOSED spec, and no change to what a leg counts as a finding.
- No re-count of the shell, spawn-idiom, long-block, citation and pinned-figure ledgers. Those are the main
  loop's records.
- No work on the `leak shapes` red, which a wedged shell on this node caused.
- No waiver for the pushed range. `tools/memory-tree/routed_commits.py` reads none there by design.

### Edges

- **consumes-from** external — the sweep's printed reds, taken by the main loop on 2026-12-20
- **hands-off** external — the owner's word on the three refused commits, which the push needs; the main loop files the ask

## 4. Design

### Evidence

The legs were not run for this spec, because the role guard keeps them from this role. The causes were read
in this tree at the base. The main loop held S1 to S6 as a patch. Over a tree with it applied, the six legs
of S1 to S5 printed green on 2026-12-20, and each hunk was checked here against the code it edits.

| item | leg and its command | cause | fix |
|---|---|---|---|
| S1 | slow suites carry the opt-in block · `python tools/check-slow-suites.py` | unit 1011 raised the leg's ceiling to 2007 s, past the 300 s bound, and the suite carries no block | the block and its call |
| S2 | govkit selfcheck · `python tools/govkit/govkit.py selfcheck` | units 36 and 2 added two descriptor keys and their readers, and no row names those readers | three reader entries |
| S3 | step-gate · `python tools/govkit/step_gate.py` | units 28 and 962 took 29 surfaces away and no row names one | two retired rows, and their ledger rows |
| S4 | docs · `python tools/govkit/docs_leg.py` | unit 1008's help block uses three flags the usage row does not declare | the flags and the anchor |
| S4 | help page commands · `python tools/govkit/docs_leg.py --run` | that block holds `<...>` placeholders, which the shell reads as redirects | the `run: no` marker |
| S5 | every held leg is budgeted, every budget row resolves · `bash tools/run-gates/run-selftests.sh --check` | unit 1001 added two plants to one module and one to the other | the two rows |
| S6 | none; the plant `record-relay` of `tools/runtime/mirror.py` | TOOL-dLinkedLibrary-9 made `origin` a key of every answer, and unit 44's mirror branch lacks it, so `record show` raises `KeyError` | the key |
| S7 | install-prefix (shipped surface) · `bash tools/check-install-prefix.sh` | unit 1006's probe joins the quoted `loop` to `budget.py` | the name read from the tuple |
| S8 | method carriers (every pointer declared) · `bash tools/memory-tree/check-method-carriers.sh` | units 968 to 973 moved prompt texts that cite the method into the units file | one declared row |
| S9 | memory hygiene, check 25 · `bash tools/memory-tree/check-memory-hygiene.sh` | unit 28 moved the suite that spec names | the new path |
| S10 | routed commits name a specced unit · `python3 tools/memory-tree/routed_commits.py` | three pushed commits broke the rule | three waived shas |
| S11 | transition-audit arms · `bash tools/memory-tree/transition-audit.test.sh` | unit 33 tracked a hook the wiring list does not name | the name |

### The opt-in block

The call is `check_suite_grant(os.path.basename(sys.argv[0]), "the loop budget fixtures leg")`. It sits in the
`--selftest` branch alone, so the verbs and `--fixture --plant <case>` ask for nothing. The next line pops
`CLAUDECODE`, so a child the suite starts is not asked again. The other Python suites do the same.

From then on an agent starts this leg only where the owner has typed `slow suites: budget.py`. That covers
the quiet re-reading unit 1011 left to the main loop.

### The reader entries

- Top level: `toolchain`, read by `{prefix}/runtime/conformance.py`.
- Table `toolchain`: `node`, read by the same file. The runtime kit spells `toolchain` as a table with a
  floor, and the other kits spell it as a list. Only a table is walked.
- Table `command`: `terminal`, read by `{prefix}/runtime/next.py`.

### The two retired rows

Both go after the row `codebase-map/reuse-lookup`, each under a comment that names its unit.

- `unattended/hook-files`, successor `runtime/unattended-hooks-to-packs`. Its surfaces are the `file:` and the
  `installable:` member of nine files under `{prefix}/unattended/`: the `.js` and `.fragment.json` of
  `gate-guard`, `mail-notice`, `stall-recorder` and `stop-guard`, and `run-lease.js`.
- `memory-tree/shape-run-review-fields`, successor `none`. Its surfaces are
  `record-kind-schema:shape-run.<field>` for `Round`, `Intensity`, `At`, `Raw`, `Confirmed`, `Refuted`,
  `Unverified`, `Blocker`, `High`, `Medium` and `Low`. `SHAPE_FORM_FIELDS` in
  `tools/memory-tree/build_records.py` still requires each of them of a review's record, so no adopter's
  record changes its grade.

The ledger rows follow the TAB-separated form of the rows there, with count `1`:

| id | commit | disposition |
|---|---|---|
| `unattended/hook-files` | 49e8d0c543969383d60bc30c00b1048479a7623f | `carried:TOOL-dWellOiledMachine-28` |
| `memory-tree/shape-run-review-fields` | b05c7e2fab715a2e1bbfd3cb4f92b229a0d9f4a7 | `carried:TOOL-dWellOiledMachine-962` |

### The budget rows

Neither row is a reading, and each note says so. Definition: 88 x 63/61 is 90.9, so 91. Position: 461 x 49/48
is 470.6, so 471. A note holds exactly one `plants=` token, so the older count in the position note becomes
`(then 48 plants)` and the older token in the definition note goes.

### The other small edits

- S4: the marker line is `<!-- run: no — needs the reader's own primary tree and user, placeholders the shell
  reads as redirects -->`, on one line directly above the fence. The anchor's fingerprint goes from `915d9434`
  to `a8e62710`, which the usage row with its three new flags hashes to.
- S7: `homes = ("loop", "memory-tree")` goes above the copy loop, which then zips `homes`. The budget path
  becomes `kit.parent / homes[0] / "budget.py"`.
- S8: `python tools/memory-tree/ratchet.py widen method-carriers --key tools/workflows/instructions.toml --reason "<why>" --unit TOOL-dWellOiledMachine-1013`.
  The door writes the widen record under this build's `build/` folder and the ledger row. The reason: the file
  holds the source of the harness prompts, which name the method by path and section and restate none of it,
  and the two scripts rendered from it are declared already.
- S11: the name goes last in the list. Check H prints a note and never changes the exit code. In a tree that
  does not track the hook it prints one skip. The `check-wiring` row of `memory/project/fork-ceilings.txt`
  measures a repository with no tracked hook, so it never enters that loop.

### The three commits

| waived as | what it is | refused for |
|---|---|---|
| `a398a9de9245` | a records commit that re-rendered a template over unit 4's intake row | it names no unit |
| `955f0b1ba705` | unit 39's pass-leg fixes | 4 paths, over the lane's 3 |
| `9ddbe4f73ed1` | unit 10's red fix | 92 lines, over the lane's 69 |

Their history is pushed, so it stands. The waiver clears the half that grades the whole history. The half
that grades the pushed range reads no waiver, so the push is still refused, and it waits for the owner. The
comment says both.

### Inventory

| minted | kind | lexicon cell |
|---|---|---|
| `check_suite_grant` in `tools/loop/budget.py` | function, a canonical copy | Python function, verb `check` |
| `unattended/hook-files`, `memory-tree/shape-run-review-fields` | retired ids | none |

### Files touched (estimate)

- S1: `tools/loop/budget.py`, `memory/map/generated/symbols.json` by the codebase map's generator with `--write`
- S2: `tools/govkit/govkit.py`
- S3: `tools/govkit/registry.toml`, `memory/project/landed-steps.txt`
- S4: `tools/govkit/usage.toml`, `help/runtime.md`, `help/concepts/instruction-layer.md`
- S5: `tools/run-gates/selftest-budgets.txt`
- S6: `tools/memory-tree/record_find.py`
- S7: `tools/roles/adopt-roles.test.sh`
- S8: `memory/project/method-carriers.txt`, and one widen record the door names under
  `memory/builds/dWellOiledMachine/build/`
- S10: `.memory-tree.conf`, `memory/guides/SESSION-KICKOFF.md`
- S11: `tools/check-wiring.sh`

### Alternatives rejected

- Lower the loop budget leg's ceiling below the bound. Its one reading is 669 s.
- Amend the three commits. They are pushed, and a rewrite breaks every record that names a later sha.
- Drain the kit name in S7 through a new variable for one use. The tuple is already there.

## 5. Production-readiness checklist

- security — no check is weakened. S1 adds a refusal, and S10 excuses three named commits in the history
  half alone.
- perf / scale — N/A — no leg or verb does more work, but for one more hook that check H compares.
- error / empty / loading states — S6 removes a traceback from `record show` on a node that lacks the record.
- observability — each leg's own line names what is left.
- risks — after S1 the main loop cannot re-read the loop budget leg without the owner's typed line. S10
  leaves the push refused until the owner answers.
- testing — the criteria in §6. The arms that observe them exist already, so §7 declares none.
- migration — an adopter that holds the old hook files reads them as retired files at its next update. No
  record changes.
- user docs — `help/runtime.md` and `help/concepts/instruction-layer.md` (S4).

## 6. Acceptance criteria

- **AC1** — When a probe takes the text between the two `suite_grant_py` marker lines of
  `tools/lib/suite_grant.py` and of `tools/loop/budget.py`, the two are equal and not empty. And
  `grep -c "^        check_suite_grant(os.path.basename(sys.argv\[0\])" tools/loop/budget.py` prints `1`.
  Red when: the block is missing, edited, or never called. At the base the second file has no marker.
- **AC2** — When a probe imports `tools/govkit/govkit.py` and calls `check_descriptor_keys` over the tree's own
  `read_descriptors` answer, the findings list is empty.
  Red when: a descriptor carries a key no row declares, or a cited reader never quotes its key.
  figure: PINNED 2026-12-20 at 6cefec6c2, the list holds 10 findings.
- **AC3** — When `python tools/govkit/upgrade_steps.py list --ids > "$SCRATCH/ids.tsv"` runs, the file holds
  `unattended/hook-files` and `memory-tree/shape-run-review-fields`. Then
  `python tools/lib/legacy_ledger.py compare landed-steps --measured "$SCRATCH/ids.tsv"` prints nothing. And a
  probe that loads `tools/govkit/registry.toml` with `tomllib` counts 18 surfaces on the first row and 11 on
  the second, and no `file:` path of the first is tracked.
  Red when: a retired row has no ledger row, its successor is no live step, or a moved file is left out.
- **AC4** — When `python tools/govkit/docs_leg.py --fingerprints` runs, its line for
  the renderer's script row, the one with no `#`, holds `a8e62710`, and `grep -c "render_playbook.py a8e62710" help/concepts/instruction-layer.md`
  prints `1`. And `grep -A 1 "run: no — needs the reader" help/runtime.md` prints the marker and then the
  opening fence.
  Red when: the flags and the anchor move apart, or a line stands between the marker and its block.
- **AC5** — When a probe imports `tools/loop/loop_lib.py` and `tools/loop/position.py`, the length of each
  `PLANTS` equals the one `plants=` token in the note of its row in `tools/run-gates/selftest-budgets.txt`.
  Red when: a plant is added and its row is not, or a note holds two tokens.
  figure: 63 and 49 are DERIVED by the import, read on 2026-12-20.
- **AC6** — When `python tools/runtime/mirror.py --fixture --plant record-relay` runs, it prints
  `PASS record-relay`.
  Red when: the mirror's answer lacks a key its reader prints. At the base it prints `FAIL` and
  `KeyError: 'origin'`.
  cost: about half a minute.
- **AC7** — When `grep -nF '"loop" / ' tools/roles/adopt-roles.test.sh` runs, it prints nothing, and
  `grep -cF 'kit.parent / homes[0] / "budget.py"' tools/roles/adopt-roles.test.sh` prints `1`.
  Red when: the probe still joins a quoted kit name to a file. At the base the first prints one line.
- **AC8** — When `grep -c "^tools/workflows/instructions.toml" memory/project/method-carriers.txt` runs, it
  prints `1`, and the record its `widened:` field names is a file that lists that path under `Keys`.
  Red when: the row is typed by hand and no record gives its reason.
- **AC9** — When `grep -c "unattended/gate-guard.test.sh"` runs over
  `memory/builds/dConvergedCharter/spec/2026-11-03-spec-PLAY-dConvergedCharter-8.md`, it prints `0`, and
  `git ls-files tools/runtime/gate-guard.test.sh` prints that path.
  Red when: the spec names a reader the tree does not hold.
- **AC10** — When `grep "^ROUTED_COMMIT_WAIVED=" .memory-tree.conf | grep -oE "a398a9de9245|955f0b1ba705|9ddbe4f73ed1" | wc -l`
  runs, it prints `3`. And `git log -1 --format=%H -- memory/guides/SESSION-KICKOFF.md` names the commit that
  moved `.memory-tree.conf`.
  Red when: a sha is missing, or the manifest's stamp is left behind.
- **AC11** — When `grep "^GOV_WIRING_HOOKS=" tools/check-wiring.sh` runs, the line it prints holds
  `prepare-commit-msg`.
  Red when: a tracked git hook is absent from the list, as this one is at the base.

## 7. Gates

`slow suites carry the opt-in block` · `govkit selfcheck` · `step-gate` · `ratchet (both ways)` · `ratchet (never gains)` · `docs` · `help page commands` · `every held leg is budgeted, every budget row resolves` · `install-prefix (shipped surface)` · `method carriers (every pointer declared)` · `memory hygiene` · `routed commits name a specced unit` · `transition-audit arms` · `roles adopter self-test` · `loop budget fixtures` · `check-wiring self-test` · `spawn budget (forks per hot entrypoint)` · `python resolver (behaviour + inline parity + idiom ban)` · `codebase-map coverage + freshness` · `lexicon naming predicates` · `spec tokens (a spec's own names resolve)` · `kit/dogfood doc parity` · `adopt instructions selftest` · `straggler-guard arms` · `recall floor` · `recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures`

What these gates do not check: no leg reads whether a budget row scaled from an older proxy is near the
leg's true cost. The carriers leg reads that a file is declared, and not that it points rather than restates.
The waiver list is graded for staleness, and not for whether the owner agreed.

## 8. Open questions

- **F1 — Which row names the nine moved hook files (S3)?**
  (a) A `[[retired]]` row whose successor is the step that moves the settings entries. (b) More `surfaces` on
  that step, `runtime/unattended-hooks-to-packs`, which has not reached main yet. (b) is one row fewer, but
  the step touches none of those files, so its row would claim a change its `up` does not make.
  Recommendation: (a).
  RESOLVED (agent, 2026-12-20, delegated): (a), under the run's M3 mandate. widens: none · relaxes: none
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-20 · initial draft, by the brief 2026-12-20-prompt-TOOL-dWellOiledMachine-1013-adopt-brief.
  Beyond the brief: S11, a red the sweep printed after the brief was written.

## 10. Reuse audit

No new seam is built. Each repair uses the registry, ledger or verb that the leg's own remedy names: the canonical
block of `tools/lib/suite_grant.py`, the `DESCRIPTOR_KEYS` and `[[retired]]` rows, `docs_leg.py --fingerprints`,
the widen door of `tools/memory-tree/ratchet.py`, and the waiver key. S6 calls `read_record_origin`, the function
the other branch of the same read calls. The existing plants and arms observe each one. The build's reuse scout is
`memory/builds/dWellOiledMachine/build/2026-10-26-build-TOOL-dWellOiledMachine-1-reuse-scout-a.md`. Specs 1009 to
1011 are the precedent for clearing a leg's reds at their sites.

Recall terms used: `python tools/memory-recall/query.py "clearing gate reds: an opt-in block for a slow suite, a retired surface row, a method carrier row and a waived routed commit" --terms "suite_grant opt-in-block DESCRIPTOR_KEYS retired surfaces step-gate landed-steps method-carriers widen plants budget ROUTED_COMMIT_WAIVED install-prefix"`
