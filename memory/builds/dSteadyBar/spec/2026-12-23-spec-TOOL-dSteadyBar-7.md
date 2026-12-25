# TOOL-dSteadyBar-7 — the run-log suite's bypass arm gets a trusted copy laid out as the real one, and its exit table gains the two sites it lacks

**Status:** CLOSED · rev-2 · 2026-12-24 · node d · Tier-2 · base e0f261ed · streams tooling · order 7 · closes TOOL-dTrackedAtlas-13

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-1-agent-ledger.md) | log | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-build-TOOL-dSteadyBar-7-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dSteadyBar-7-acceptance-ledger.md) | log | — |
| [2026-12-23-build-TOOL-dSteadyBar-7-deviation-11.md](../build/2026-12-23-build-TOOL-dSteadyBar-7-deviation-11.md) | deviation | — |
| [2026-12-23-build-TOOL-dSteadyBar-7-widen-3.md](../build/2026-12-23-build-TOOL-dSteadyBar-7-widen-3.md) | widen | — |
| [2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md](../build/2026-12-24-build-TOOL-dSteadyBar-1-reuse-scout.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 TOOL-dSteadyBar-12 |
| [2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md](../prompts/2026-12-23-prompt-TOOL-dSteadyBar-1-brief.md) | research | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |
| [2026-12-24-prompt-TOOL-dSteadyBar-7-2-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-7-2-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-7-4-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-7-4-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dSteadyBar-7-fold.md](../prompts/2026-12-24-prompt-TOOL-dSteadyBar-7-fold.md) | research | — |
| [2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md](../reviews/2026-12-24-review-TOOL-dSteadyBar-1-closing-diff-round1.md) | diff-review | TOOL-dSteadyBar-1 TOOL-dSteadyBar-2 TOOL-dSteadyBar-3 TOOL-dSteadyBar-4 TOOL-dSteadyBar-5 TOOL-dSteadyBar-6 TOOL-dSteadyBar-8 TOOL-dSteadyBar-9 TOOL-dSteadyBar-10 TOOL-dSteadyBar-11 |

<!-- /gen:spec-records -->

## 1. Goal

`.githooks/pre-push.runlog.test.sh` is red on the daily held job in two arms. The bypass arm `BYP` lays the
hook's kits where the hook reads them as the pushing repository's own, and copies a policy reader that
no longer runs. The exit arm `EXITS` holds a table that two later hook changes left behind. This unit
mends both arms, so the suite grades the hook's run-log line again.

## 2. Scope (IN)

- **S1** — The suite's trusted hook copy moves from `$WORK/hooks` to `$WORK/gov/hooks`, and the kits `BYP` lays
  beside it move to `$WORK/gov`. The clone at `$WORK/work` then has no kit in its parent directory.
  Observed by AC1 and AC4.
- **S2** — `BYP` copies the policy kit's whole reader, its file list derived from the kit: `policy.py`, each
  module beside it that it imports, and each data file beside it except the kit descriptor. Observed
  by AC1 and AC2.
- **S3** — The exit table gains one row for the secret-value refusal, marked `exempt:` with its reason, and
  the `bar-refused` row's site count moves from 5 to 6. Observed by AC3.
- **S4** — The suite's `shell-role` count rises through a widen record, since the suite grows.
  Observed by AC5.
- **S5** — The suite is green on the daily held job at the default branch's tip, which is the ask's accept
  line. NOT OBSERVED by this unit: the job runs on the default branch after the owner's landing.

## 3. Non-goals (OUT)

- `.githooks/pre-push`. No line of the hook is wrong for this fixture, and this unit edits no product code.
- The kit resolver's parent probe. A kit directory beside a real repository would still make the hook
  refuse the push. That fails safe, and it names the file it will not run.
- The hook's rung beside its own copy, which prints a path relative to the nearest `.git` ancestor. It cannot
  resolve a kit under the trusted copy where no such ancestor exists. The fixture supplies one.
- The same short policy list in `.githooks/pre-push.test.sh`, which is TOOL-dSteadyBar-5's.
- The secret scan in these fixtures. Its refusal is armed in `.githooks/pre-push.test.sh`.
- Any whole-suite run without the owner's typed opt-in.

### Edges

none

## 4. Design

### What is red, and why

The logged run is 51049694464 at `dcfa9270`: eleven `FAIL` lines, six from `BYP` and five from `EXITS`, PINNED.
Each cause was reproduced on node d on 2026-12-23 with an excerpt of the suite: its own setup followed
by one arm, written under the scratchpad.

| Arm | Cause | Class |
|---|---|---|
| `BYP`, all six lines | the kits sit in the clone's parent directory, so the hook reads them as the pushing tree's | own |
| `BYP`, the refusal text | the copied `policy.py` cannot import `presets`; hidden by the row above | own |
| `EXITS`, the unknown exit | the secret-value refusal has no row | own |
| `EXITS`, the site count | `bar-refused` has a sixth site, newer than the logged run | own |
| `EXITS`, `refuse-bypass` unseen | follows from `BYP` | own |

**The layout.** `resolve_kit_dir` probes the parent of the directory it is handed
(`tools/lib/resolve_kit_dir.py@00b26e94:48`). For the clone at `$WORK/work` that parent is `$WORK`, where the
arm lays its kits. The hook takes the hit as a path of the pushing tree and refuses it, since the pushed
commit does not track it. The run ends `refuse-bar` where the arm owes `refuse-bypass`. The real trusted copy
sits at `<git-common-dir>/gov/hooks`, whose kits are never in the clone's parent.

**The policy copy.** `tools/policy/policy.py#validate` imports `presets` for every policy file since
TOOL-dWellOiledMachine-54. The arm copies `policy.py`, `budgets.py`, `catalogue.toml` and `caps.toml`.

**The table.** TOOL-dWellOiledMachine-17 added `write_refusal secret-value` at
`.githooks/pre-push@529c110c:1038`. Its token pairs with no run-log decision in `write_refusal`, as
`policy-unrecorded` pairs with none. TOOL-cFencedWalk-2 added the sixth `bar-refused` site, the refusal of
a declared bar that does not read.

| Excerpt | Hook root and policy copy | `FAIL` lines |
|---|---|---|
| `BYP` | as shipped | 6 |
| `BYP` | hook root moved | 1, naming `presets` |
| `BYP` | hook root moved, whole reader copied | 0 of 8 assertions |
| `EXITS` | as shipped | 6 |
| `EXITS` | the secret-value row added | 4 |
| `EXITS` | both rows mended | 0 of 14 assertions |

All figures are PINNED, measured on 2026-12-23 on node d.

### The change

`build_scratch` makes `$WORK/gov/hooks` and an empty `$WORK/gov/.git`, and sets `HOOK` and `core.hooksPath` to the
new place. The marker directory is needed because the resolver prints a hit relative to the nearest
`.git` ancestor, and the hook joins that path onto the directory it searched from. Every other line of
the suite names the hook through `$HOOK`, so nothing else moves.

`BYP` lays `memory-tree` and `run-gates` as today under `$WORK/gov`, and drops `policy` from its loop. The policy
kit is copied from a derived list, the shape TOOL-dSteadyBar-5 uses in its own suite:

```bash
rel=$(resolve_kit_dir "$PY" policy policy.py "$kr") || { check "BYP the policy kit resolves" missing found; return 1; }
mkdir -p "$WORK/gov/policy"
for r in policy $(sed -nE 's/^ *(import|from) ([a-z_]+).*/\2/p' "$SRC/$rel/policy.py" | sort -u); do
  [ ! -f "$SRC/$rel/$r.py" ] || cp "$SRC/$rel/$r.py" "$WORK/gov/policy/" || return 1
done
for r in "$SRC/$rel"/*.toml; do [ "${r##*/}" = kit.toml ] || cp "$r" "$WORK/gov/policy/" || return 1; done
```

The arm's closing `rm -rf` names the three directories at their new place.

The new table row sits after the `policy-unrecorded` row:

```bash
printf '%s\t%s\t%s\n' 'write_refusal secret-value "$why"; RUNLOG_CLEAN=1; exit 1' 1 'exempt: the secret value scan refusal, whose token pairs with no run-log decision and which is reachable only with the runtime kit secret scan beside the hook, which this suite does not build; armed by pre-push.test.sh (TOOL-dWellOiledMachine-17 AC3)'
```

The row takes the form the owner approved for this table on 2026-12-03, recorded in
`memory/builds/aMendedHold/build/2026-12-03-build-TOOL-aMendedHold-1-owner-decisions.md`.

The suite stands at its `shell-role` count with no slack. The added lines are admitted through
`python tools/memory-tree/ratchet.py widen shell-role`, with this unit's id and the suite's path as its key.

### Inventory

none — no name is added: the change moves paths, one copy loop, one table row and one count.

### Files touched (estimate)

- `.githooks/pre-push.runlog.test.sh`
- `memory/project/shell-role.txt`
- `memory/builds/dSteadyBar/build/`, the widen record the ratchet writes

### Alternatives rejected

- Teaching the hook to skip a kit in the clone's parent. The refusal is the safe answer, and a fixture is
  no reason to loosen a check that guards which code grades a push.
- Moving the clone one directory down instead. The kits would still sit beside a layout no real install
  has, and the arm's other fixtures name the clone's path.
- Adding `presets.py` to the list by name. The next import breaks the arm again.
- Giving `secret-value` a run-log decision. That is a hook change with its own readers, and no reader asks
  for it.

## 5. Production-readiness checklist

- security — N/A: a test file. The hook's refusals are read, never changed.
- perf / scale — one `sed` and one `sort` more in one arm; the arm's excerpt runs in about 70 s, PINNED on
  node d on 2026-12-23.
- error / empty / loading states — a policy kit that does not resolve reds by name, as the other two do.
- observability — `BYP` prints the hook's own refusal text when it reds.
- risks — the derivation reads plain `import` and `from` lines only. A module reached another way reds the
  refusal-text assertion, whose output names it.
- testing — §6, by excerpts of the suite. The whole suite is owed on the owner's opt-in.
- migration — N/A: no stored shape moves.
- user docs — N/A: no user-facing behaviour changes.

## 6. Acceptance criteria

- **AC1** — When an excerpt holding the suite's setup and `check_byp_refused` runs, it prints no `FAIL` line, and
  the fixture's `pre-push-refusal` file opens with `bypass-refused`.
  Red when: `HOOK` is put back at `$WORK/hooks` with the kits in `$WORK`; the refusal is `bar-refused`. That excerpt
  alone prints five `FAIL` lines, and six once it pushes `main` before the arm, as `check_ac1_decisions` does in
  a whole run. On a first push the remote has no `main` tip, so the hook reads no policy at it and the arm's
  own push of `main` lands; the refusal of that push is the sixth line.
  cost: about 70 s, PINNED on 2026-12-23.
  fixture: the excerpt lives under the scratchpad, and it is never the whole suite.
- **AC2** — When `$WORK/gov/policy` is listed after the arm's copy loop, it holds `presets.py` and no `kit.toml`.
  Red when: the list is typed again without `presets.py`; the hook's output holds `No module named 'presets'`.
- **AC3** — When an excerpt holding `scan_exit_sites`, the exit table and `check_exits` runs over the shipped hook,
  it prints no `FAIL` line.
  Red when: the `secret-value` row is removed; the unknown exit prints with its text.
- **AC4** — When an excerpt holding `check_ac1_decisions` and `check_ac7_spawns` runs over the moved hook root, it prints
  no `FAIL` line, and each spawn count with the writer on equals its baseline.
  Red when: the hook at `$WORK/gov/hooks` is not the one git runs; the decision lines are missing.
- **AC5** — When `python tools/gate-lint/sh_hygiene.py --shell-role memory/project/shell-role.txt . ':!memory/'` runs, it
  prints no line naming the suite.
  Red when: the suite grows and its row does not; the line names both counts.

## 7. Gates

`pre-push run-log line` · `pre-push self-test` · `pre-push bar self-test` · `push-main self-test` · `lexicon naming predicates` · `portability (shell lines only shrink)` · `recall floor` · `recall floor arms` · `memory hygiene`

No arm is added or moved. `BYP` and `EXITS` are the arms, and both are red at the base. The suite is slow and
held, so its run at the close is owed and starts only on the owner's typed opt-in.

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-23 · initial draft.
- rev-2 · 2026-12-24 · §6 AC1 · under the fold record `2026-12-24-prompt-TOOL-dSteadyBar-7-fold`, folds
  `2026-12-23-build-TOOL-dSteadyBar-7-deviation-11` (editorial): AC1's red states the count of `FAIL` lines with
  and without `main` pushed first. The change is as designed, and no scope item or criterion label moves.

## 10. Reuse audit

The seams extended are the suite's own: `build_scratch`, the copy loop of `check_byp_refused` and the exit
table with its `exempt:` form. No existing seam fits the policy copy outside a suite: `house_index.py` lists
`resolve_kit_dir` and no helper that copies a kit, so the unit repeats TOOL-dSteadyBar-5's derivation inline.
The two suites ship apart and share no library. TOOL-aMendedHold-23 diagnosed the layout cause and left it
to a later unit; its table of two layouts agrees with the one above. The build has no scout record to cite.

Recall terms used: refuse_wrong_shell coverage population exit table bypass run log fixture parent probe
resolve_kit_dir held suite 8.3 short name change feed census literal-python prefix token
