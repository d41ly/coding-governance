# TOOL-dKeyedImage-1 — a counted pin's `-2` step writes, restores and stages its before-image under its own id

**Status:** INPROGRESS · rev-2 · 2026-12-24 · node d · Tier-2 · base 8674b893 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-24-build-TOOL-dKeyedImage-1-1-acceptance-ledger.md](../build/2026-12-24-build-TOOL-dKeyedImage-1-1-acceptance-ledger.md) | log | — |
| [2026-12-24-build-TOOL-dKeyedImage-1-deviation-1.md](../build/2026-12-24-build-TOOL-dKeyedImage-1-deviation-1.md) | deviation | — |
| [2026-12-24-build-TOOL-dKeyedImage-1-deviation-2.md](../build/2026-12-24-build-TOOL-dKeyedImage-1-deviation-2.md) | deviation | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-1-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-1-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-2-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-2-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-3-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-3-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-4-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-4-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-5-builder.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-5-builder.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-6-prompt-writer.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-6-prompt-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-7-spec-writer.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-7-spec-writer.md) | log | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-brief.md) | research | — |
| [2026-12-24-prompt-TOOL-dKeyedImage-1-fold.md](../prompts/2026-12-24-prompt-TOOL-dKeyedImage-1-fold.md) | research | — |

<!-- /gen:spec-records -->

## 1. Goal

The three `<entry>/<pin>-pin-to-ledger-2` steps write their before-image under the retired
predecessor's id, so `govkit update --write` and `--rollback` stage none of what they write and
restore (dMendedShelf round-2 H1). This unit keys the image to the `-2` row's own id, gives the
program a `down` that reads only that image, runs every phase of the program from an arm (M1), and
states and fixtures the rollback refusal the predecessor's retirement causes (M2).

## 2. Scope (IN)

- **S1** — `tools/govkit/steps/conf_pins_home_dir.py#cmd_up` writes the before-image at
  `.governance/steps/<entry>/<pin>-pin-to-ledger-2.before.json`. It still ends in the frozen
  predecessor's `cmd_up`, run while the predecessor module's `derive_step_id` answers the `-2` id for
  that one call and restored in a `finally`, so no predecessor byte moves. Observed by AC1.
- **S2** — A `down` verb, `conf_pins_home_dir.py#cmd_down`, restores through
  `STEPS.write_from_before_image` from the `-2` image only. Where that image is absent it restores
  nothing and exits 0; it never reads the predecessor's image. Usage widens to `up|down`, and a key
  that is not a counted pin stays a usage error, exit 2. Observed by AC2 and AC3.
- **S3** — The `down` argv of the three `-2` rows names `conf_pins_home_dir.py down`: two rows in
  `tools/memory-tree/kit.toml` and one in `tools/codebase-map/kit.toml`. Each `witness` argv stays the
  predecessor's, and each row's comment says which verbs are whose. Observed by AC4.
- **S4** — The docstring of `conf_pins_home_dir.py` states the image id, the down's no-fallback rule
  and its reason, and replaces its WHAT IT DOES NOT CHECK sentence, which S2 makes false. Observed by
  AC9.
- **S5** — A govkit selftest arm spawns `up` and `down` of `conf_pins_home_dir.py` over a scratch
  clone (M1). The census exemptions the new arms pay come out of `STEP_RUN_EXEMPT`: the
  `conf_pins_home_dir.py` up row, and the `conf_pins_to_ledger.py` up and witness pairs, which the
  S6 arm spawns. Observed by AC3 and AC8.
  **Readers:**
  by name: `tools/govkit/selftest.py`, whose `check_step_census` and `derive_unrun_steps` spell
  `STEP_RUN_EXEMPT`.
  by value: `tools/govkit/selftest.py`, whose `derive_unrun_steps` compares each pair with the spawns
  seen, printing `stale` for a pair an arm ran and `unrun` for one neither ran nor exempt.
- **S6** — A govkit selftest arm drives the real `memory-tree/row-duplicate-pin-to-ledger-2` row
  through `run_step_walk` and then `run_reverse_walk` over a scratch clone whose conf assigns the pin,
  once with a fresh receipt and once with a receipt recording the predecessor `applied`, and asserts
  the staged paths each walk leaves (H1). Observed by AC5.
- **S7** — The `upgrade-walk` leg's `up` and `down` cases assert, for release-0, that the
  `memory-tree/row-duplicate-pin-to-ledger-2` image and every path it lists are staged after the
  walk, and staged again after the rollback to the pin. Observed by AC5.
- **S8** — The rollback refusal a receipt meets when it records `applied` a predecessor whose row now
  has a successor is stated in §4 and on `help/upgrade-steps.md` with its remedy. A govkit selftest
  arm asserts it, with a twin receipt the refusal must pass (M2). Observed by AC6.
- **S9** — `help/upgrade-steps.md` names the staging the `up` and `down` cases now assert. Observed
  by AC6.

## 3. Non-goals (OUT)

- No byte of `tools/govkit/steps/conf_pins_to_ledger.py` changes. Four landed rows other than the
  retired three name it, so `step-rows-frozen` reds any edit.
- No change to the walk's machinery in `tools/govkit/upgrade_steps.py`. The refusal in
  `derive_reverse_steps` stays as it is, and so do `run_step_walk`, `run_reverse_walk` and the
  image helpers.
- No edit to dMendedShelf's records or specs. Its B1, M3 and L1 stay that build's, and spec
  TOOL-dMendedShelf-5 is not amended: the M2 statement lives here and on the help page.
- No new gate leg, and no change to any leg's ceiling.
- No class gate over `.governance/steps/`. §4 "Alternatives rejected" records why: run over release-0
  it reds on a landed twin this unit does not own.
- No correction of `playbook/adopter-rules-to-overlay-2`, the landed twin. Its edge is below.

### Edges

- **consumes-from** external — dMendedShelf's branch at `8674b893`, which adds the three `-2` rows,
  `conf_pins_home_dir.py` and their `[[retired]]` rows. Without that branch there is nothing to key.
- **hands-off** external — the twin `playbook/adopter-rules-to-overlay-2`, landed on main, whose up
  and down run `tools/govkit/steps/adopter_rules_to_overlay.py` with
  `STEP_ID = "playbook/adopter-rules-to-overlay"`
  (`tools/govkit/steps/adopter_rules_to_overlay.py@afcfe177:40`, its row at
  `tools/govkit/entries/playbook.kit.toml@075d559e:37`). It writes under the predecessor's id as H1
  does, so `update --write` leaves its writes unstaged. Being landed, its correction is a `-3`
  successor, and the `.governance/steps/` class gate rejected below becomes possible once it lands.

## 4. Design

### The defect, read at the base

`conf_pins_home_dir.py#cmd_up` ends in `return pre.cmd_up(cr, target, key)`
(`tools/govkit/steps/conf_pins_home_dir.py@ea40b267:52`). The predecessor writes its image through
`STEPS.write_before_image(target, derive_step_id(key), derive_after)`
(`tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:193`). `derive_step_id` answers
`<entry>/<pin>-pin-to-ledger` (`tools/govkit/steps/conf_pins_to_ledger.py#derive_step_id`).
`upgrade_steps.py#derive_image_path` keys the file off the id it is handed. Every walk read keys off
the row's own id: move 5 of `run_step_walk` stages
`read_image_paths(target, row.id)` (`tools/govkit/upgrade_steps.py@8fbdc4c6:2329`), move 1 stages a
killed up's image the same way (`tools/govkit/upgrade_steps.py@8fbdc4c6:2311`), and the reverse walk
reads its paths before the down and stages them after
(`tools/govkit/upgrade_steps.py@8fbdc4c6:2477`, `tools/govkit/upgrade_steps.py@8fbdc4c6:2515`). With
no `-2` image all of these read `[]`.

Observed at `8674b893` on node d, 2026-12-24 (PINNED). The program probe: `conf_pins_home_dir.py up`
over a clone of this tree with `ROW_DUPLICATE_PIN="3"` appended wrote
`.governance/steps/memory-tree/row-duplicate-pin-to-ledger.before.json` and no `-2` image. The walk
probe: `run_step_walk` over the same clone with the real `-2` row recorded it `applied`, and
`git diff --cached --name-only` printed nothing. The rollback probe: after a commit,
`run_reverse_walk` recorded it `rolled-back` with nothing staged, while the working tree held the
restored `.memory-tree.conf` and the predecessor image's deletion.

### The up

```python
def derive_own_id(pre, key):
    """The `-2` row's id: the predecessor's `derive_step_id`, suffixed."""
    return pre.derive_step_id(key) + "-2"

def cmd_up(pre, cr, target, key):
    ...                                   # the mkdir, unchanged
    own, was = derive_own_id(pre, key), pre.derive_step_id
    pre.derive_step_id = lambda _key: own
    try:
        return pre.cmd_up(cr, target, key)
    finally:
        pre.derive_step_id = was
```

The predecessor's `cmd_up` reads `derive_step_id` as a module global at call time, so the swap
reaches it. A scratch probe of exactly this swap, at `8674b893` over the clone above, wrote the image
under the `-2` id, and `write_from_before_image` at that id restored `.memory-tree.conf` and
`memory/project/row-duplicates.txt`. The image's own `step` field is the id it was written under
(`tools/govkit/upgrade_steps.py@8fbdc4c6:1322`), so it reads the `-2` id too. The id is derived from
the predecessor's function, so the slug spelling has one owner.

### The down

`cmd_down(pre, target, key)` calls `pre.STEPS.write_from_before_image(target, derive_own_id(pre, key))`
and prints the predecessor's down line shape under its `SAY`
(`tools/govkit/steps/conf_pins_to_ledger.py#cmd_down`). It loads no conversion module, as the
predecessor's `main` loads one only for `up` (`tools/govkit/steps/conf_pins_to_ledger.py@3f2c3ea1:231`).
A path edited since the up is `write_from_before_image`'s own refusal, exit 1.

It never falls back to the predecessor's image. A rollback to a commit between the predecessor's
landing and the `-2` rows' leaves the predecessor's work in place, as that commit's tree expects.
That walk reads correctly with no fallback: a `-2` row the forward walk passed by its witness is
recorded `"via": "witness"`, and `derive_down_verdict` judges such a row with no image by its down's
exit (`tools/govkit/upgrade_steps.py#derive_down_verdict`).

The precedent is `tools/govkit/steps/spawn_guard_pack.py`, which keeps `STEP_ID` at its own `-2` id
for its up and its down (`tools/govkit/steps/spawn_guard_pack.py@4d4b5d5d:54`).

### The rows

```toml
down = ["python", "{gov}/govkit/steps/conf_pins_home_dir.py", "down", "{target}", "--key", "<KEY>"]
```

That `down` line replaces the current one in the three rows
(`tools/memory-tree/kit.toml@bb836a3f:1105`, `tools/memory-tree/kit.toml@bb836a3f:1113`,
`tools/codebase-map/kit.toml@621c1e05:236`). `up`, `witness`, `surfaces` and `needs-target` stay.

The comment above the three `[[retired]]` rows in `tools/govkit/registry.toml`
(`tools/govkit/registry.toml@ad9da1dc:265`) says which program runs each verb of the `-2` rows, so it
moves with the down. It no longer says the successors' down is the predecessor's. It names the image
the `-2` up writes at the `-2` id and the `-2` down that restores only that image. No row's field
moves.

### The arms

All three selftest arms share one scratch clone of `GOV_ROOT`, made by the same `run_gitc ... clone`
the dSP-8 AC3 arm uses (`tools/govkit/selftest.py@02d05d9f:8718`). Each case resets it to its own
commit with `git reset --hard -q` and `git clean -fdxq`. Each spawns the program from `HERE`, so
`StepSpawnPopen` records it (`tools/govkit/selftest.py#arm_step_recorder`). They are called from
`main` after `check_step_rollback` and before `check_step_census`.

`check_pin_successor_phases` (S5) runs these cases:

| case | tree | command | asserts |
|---|---|---|---|
| up | clone, `ROW_DUPLICATE_PIN="3"` appended, `memory/project` removed, committed | `conf_pins_home_dir.py up <clone> --key ROW_DUPLICATE_PIN` | exit 0, `memory/project/row-duplicates.txt` present, the `-2` image present, no predecessor image, no `no directory` on stderr |
| down | the up case's result | `... down <clone> --key ROW_DUPLICATE_PIN` | exit 0, `.memory-tree.conf` equal to its commit's bytes, no `-2` image |
| no fallback | clone with the key, after `conf_pins_to_ledger.py up` | `... down <clone> --key ROW_DUPLICATE_PIN` | exit 0, `restored nothing` printed, `git status --porcelain` unchanged |
| folded key | any | `up` and `down` with `--key ORPHAN_ID_PIN` | exit 2 each |
| no key | a `git init` scratch whose `.memory-tree.conf` assigns no pin | `up <scratch> --key ROW_DUPLICATE_PIN` | exit 0, no `memory/` and no `.governance/` created |

The no-key case is the one arm that needs no clone. The predecessor's up spawned by the no-fallback
case also pays that up's exemption row.

`check_pin_successor_staging` (S6) reads the row from `upgrade_steps.read_steps(GOV_ROOT, None, None)`
and runs `run_step_walk(GOV_ROOT, clone, receipt, receipt_doc, [row])`, then commits, then runs
`run_reverse_walk` over the same rows. The receipt is a file under the clone's `.governance/`.

| receipt | tree before the walk | after `run_step_walk` | after `run_reverse_walk` |
|---|---|---|---|
| fresh: `{"schema": 4, "steps": []}` | the key assigned | `applied`; `read_staged_paths(clone)` reads `M ` for `.memory-tree.conf` and `A ` for the `-2` image, both among the paths `read_image_paths(clone, row.id)` lists, and no listed path is unstaged | `rolled-back`; `read_staged_paths(clone)` reads `M ` for `.memory-tree.conf` and `D ` for the `-2` image, and no listed path is unstaged; the conf equals the pre-walk bytes |
| the predecessor `applied` | `conf_pins_to_ledger.py up` run, the key line appended again, committed | as the fresh row, and the predecessor image's bytes unchanged | as the fresh row, and the predecessor image's bytes unchanged |

The arm reuses the walk leg's `read_staged_paths` (S7, below). A listed path is unstaged where its
working-tree status is not a space. "Staged" is not read as a path in the cached diff. The image
lists `memory/project/row-duplicates.txt`, and over gov's clone the seed writes the bytes gov
already commits there. The path is staged with no difference from HEAD, so the cached diff omits it
and would red a correct tree (`tools/govkit/upgrade_steps.py#write_step_staged`). The status reading
still reds at `8674b893`, where the conf reads ` M` and no `-2` image exists.

The walk's witness spawns are `conf_pins_to_ledger.py witness`, which pays that exemption row.

`check_retired_pin_rollback` (S8) calls `upgrade_steps.derive_reverse_steps` over `GOV_ROOT`, its
`to_commit` the release-0 pin read from `tools/govkit/fixtures/release-0/pin.txt`. With
`memory-tree/row-duplicate-pin-to-ledger` recorded `applied`, it asserts a `Refusal` naming the id,
`[[retired]]` and `its down is owed`. With the same id recorded `rolled-back`, it asserts no refusal.
The refusal holds in a shallow clone too, since an unresolved introducing commit refuses
(`tools/govkit/upgrade_steps.py@8fbdc4c6:2385`). A probe of both receipts at `8674b893` printed the
refusal and then a returned row list.

In `tools/govkit/upgrade_walk.py` (S7), `read_staged_paths(tree)` returns every path
`git status --porcelain=v2 --untracked-files=all --ignored=matching` names, as `{path: XY}`: its
index status, then its working-tree status (`tools/govkit/upgrade_walk.py#read_staged_paths`).
`run_up_walk` stores it in `ctx` between the walk and `write_commit(t, "up")`
(`tools/govkit/upgrade_walk.py@bf1ca7c3:804`, `tools/govkit/upgrade_walk.py@bf1ca7c3:811`). The
`down` case reads its staging the same way before `write_commit(t, "down")`
(`tools/govkit/upgrade_walk.py@bf1ca7c3:839`).

- In the `up` case, the row must be recorded `applied` with no `via`. Its image must exist, and no
  path `read_image_paths(t, row.id)` lists may be unstaged: a listed path is unstaged where its
  working-tree status is not a space, and the image must also carry an index status. Each miss is an
  `add_red` line naming the path.
- In the `down` case, the paths are read from the up tree before the rollback and must not be empty,
  which is the red at `8674b893`. None may be unstaged after it, by the same reading.

Release-0 assigns `ROW_DUPLICATE_PIN`. The pin's `.memory-tree.conf.example` holds
`ROW_DUPLICATE_PIN="0"` at its line 283, and TOOL-dMendedShelf-5's walk stopped at that step's up.
Release-0 cannot carry the predecessor-`applied` receipt. Its receipt is schema 3
(`RECEIPT_SCHEMA = 3` at the pin's `tools/govkit/govkit.py`), and the predecessor landed after the
pin, so that variant lives in S6.

### The rollback refusal (M2)

The three `[[retired]]` rows (`tools/govkit/registry.toml@ad9da1dc:265`) take the predecessors out
of the live rows. Take a receipt recording `memory-tree/row-duplicate-pin-to-ledger`,
`memory-tree/record-unbound-pin-to-ledger` or `codebase-map/dossier-decisions-empty-pin-to-ledger`
`applied`, and run `update --rollback --to <rev>` with `<rev>` older than the commit that introduced
that step. `derive_reverse_steps` refuses it before any down, exit 2, and nothing is rolled back
(`tools/govkit/upgrade_steps.py@8fbdc4c6:2385`). The refusal reads
`... its down is owed and no row declares one; nothing was rolled back`. No live row declares the
predecessor's down, and the `-2` down does not stand in for it.

The remedy is a `--to` at or after the commit that introduced the retired step. That rollback passes
for this id, and the `-2` row's down there keeps the predecessor's work, as that commit expects. A
rollback further back stays refused. The working tree never moves.

`help/upgrade-steps.md` gains this under "Rolling back", after the "When." bullet that states the
general rule (`help/upgrade-steps.md@f9db4841:299`). It names the three ids, the refusal, the remedy,
and that a `-2` down restores only what a `-2` up wrote. Its `up` and `down` case lines under "How gov
proves a step before you meet it" (`help/upgrade-steps.md@f9db4841:567`) gain the staging S7
asserts.

### Inventory

| identifier | kind | where | graded by |
|---|---|---|---|
| `derive_own_id` | function | `tools/govkit/steps/conf_pins_home_dir.py` | lexicon cell `py.function snake`, verb `derive` |
| `cmd_down` | function | `tools/govkit/steps/conf_pins_home_dir.py` | lexicon cell `py.function snake`, verb `cmd` |
| `check_pin_successor_phases` | function | `tools/govkit/selftest.py` | lexicon cell `py.function snake`, verb `check` |
| `check_pin_successor_staging` | function | `tools/govkit/selftest.py` | lexicon cell `py.function snake`, verb `check` |
| `check_retired_pin_rollback` | function | `tools/govkit/selftest.py` | lexicon cell `py.function snake`, verb `check` |
| `read_staged_paths` | function | `tools/govkit/upgrade_walk.py` | lexicon cell `py.function snake`, verb `read` |

No step id is minted. The three `-2` ids already hold `landed-steps` rows
(`memory/project/landed-steps.txt@5761e33b:50`).

### Rollout

This unit lands with dMendedShelf or before it. `step-rows-frozen` grades against the push base,
`origin/main`, whose merge-base with this branch is `e0f261ed`. Neither the `-2` rows nor
`conf_pins_home_dir.py` exist there, so editing them is admitted only while dMendedShelf is unlanded.
If dMendedShelf lands first, the `-2` rows and their program are frozen, and this fix ships as `-3`
successors with a new program instead.

The kit epoch leg grades the memory-tree and codebase-map version moves against that push base.
`origin/main` reads memory-tree `2.206` and this branch `2.205`, so the version this landing carries
is settled at dMendedShelf's merge with main, and the builder confirms it on the merged tree.

### Files touched (estimate)

- `tools/govkit/steps/conf_pins_home_dir.py` — the image id, `cmd_down`, usage and docstring
- `tools/memory-tree/kit.toml` — two `-2` rows' `down` and comment
- `tools/codebase-map/kit.toml` — one `-2` row's `down` and comment
- `tools/govkit/registry.toml` — the comment above the three `[[retired]]` rows, no row's field
- `tools/govkit/selftest.py` — three arms, their `main` calls, and three `STEP_RUN_EXEMPT` pairs out
- `tools/govkit/upgrade_walk.py` — `read_staged_paths` and the `up` and `down` case assertions
- `help/upgrade-steps.md` — the refusal under "Rolling back", and the two case lines

### Alternatives rejected

- Rebuilding the predecessor's `derive_after` from its helpers and calling `write_before_image`
  with the `-2` id. That copies the 30-line closure of `conf_pins_to_ledger.py#cmd_up` beside the
  frozen original, and the two drift apart.
- A down that falls back to the predecessor's image when the `-2` image is absent. A rollback to a
  commit between the two landings would then undo work that commit's tree expects.
- A class gate: after the walk, nothing under `.governance/steps/` is unstaged. Its predicate, run
  over the real trees, reds on cases this unit does not own. Release-0 plants an adopter rule
  (`tools/govkit/fixtures/release-0/plants.toml@81431ed3:117`), so the landed twin
  `playbook/adopter-rules-to-overlay-2` writes an unstaged image there. Gov's own tree holds images
  under two retired ids, `agent-cap/spawn-guard-to-roles-pack` and `playbook/adopter-rules-to-overlay`,
  so the sibling form "every image names a live row" reds on gov at rest.
- Putting S6's two receipts in the `upgrade-walk` leg. Release-0's receipt is schema 3 until the
  walk's own schema step runs, so it cannot carry the predecessor row.

## 5. Production-readiness checklist

- security — no new input surface. The image path is `derive_image_path`'s, under its
  `check_contained`, and the key is still checked against the counted set before any read.
- perf / scale — the selftest arms add one clone of gov, about 20 to 25 seconds, PINNED on node d on
  2026-12-24 at `8674b893`. Each spawn takes about a second, PINNED the same run. No ceiling moves.
- error / empty / loading states — a down with no `-2` image prints `restored nothing` and exits 0.
  A down over an edited path refuses through `write_from_before_image`, exit 1. A folded or unseeded
  key exits 2 for both verbs.
- observability — the up's printed line is unchanged. The down prints the restored paths, or that
  there were none.
- risks — landing after dMendedShelf freezes the rows (§4 Rollout). The swap is process-local and is
  restored in a `finally`, but another caller importing the predecessor module in the same process
  during the call would read the `-2` id; the program is a one-shot CLI, and no in-process caller
  exists.
- testing — AC1 to AC6 by direct probes over a scratch clone. The arms sit in the held govkit
  selftest and `upgrade-walk` legs, owed to the owner's typed `slow suites:`.
- migration — N/A: an adopter who ran the BASE `-2` up holds an image at the predecessor's id, and
  this unit leaves it as it is. Only `dMendedShelf`'s unlanded branch ever shipped that up.
- user docs — `help/upgrade-steps.md`, S8 and S9.

## 6. Acceptance criteria

- **AC1** — When `python tools/govkit/steps/conf_pins_home_dir.py up <clone> --key ROW_DUPLICATE_PIN`
  runs over a scratch clone of the tip with `ROW_DUPLICATE_PIN="3"` appended to `.memory-tree.conf`,
  `<clone>/.governance/steps/memory-tree/row-duplicate-pin-to-ledger-2.before.json` exists and
  `row-duplicate-pin-to-ledger.before.json` does not. At `8674b893` the reverse holds.
  Red when: the id swap is missing, or is restored before the predecessor's up writes.
  cost: one clone of gov, about 25 seconds, PINNED on node d on 2026-12-24.
- **AC2** — When `python tools/govkit/steps/conf_pins_home_dir.py down <clone> --key ROW_DUPLICATE_PIN`
  then runs, it exits 0, `git -C <clone> diff --quiet HEAD -- .memory-tree.conf` exits 0, and the `-2`
  image is gone. Over a clone where only `conf_pins_to_ledger.py up` has run, the same `down` exits 0,
  prints `restored nothing`, and leaves `git -C <clone> status --porcelain` unchanged.
  Red when: the down reads the predecessor's id, or falls back to its image when the `-2` one is
  absent.
- **AC3** — When `conf_pins_home_dir.py up` and `down` run with `--key ORPHAN_ID_PIN`, each exits 2.
  When `up` runs over a `git init` scratch whose `.memory-tree.conf` assigns no pin, it exits 0 and
  creates no `memory/`. When `up` runs over a clone with `memory/project` removed and the key
  assigned, `memory/project/row-duplicates.txt` exists and stderr holds no `no directory`.
  Red when: the counted-key test in `main` loosens, the `check_assigned` guard is dropped, or the
  `mkdir` follows the predecessor's up.
- **AC4** — When `grep -n 'conf_pins_home_dir.py", "down"' tools/memory-tree/kit.toml tools/codebase-map/kit.toml`
  runs, it prints three lines, one on each `-2` row. `grep -c 'conf_pins_to_ledger.py", "witness"' tools/codebase-map/kit.toml` still prints 1, the
  `-2` row's witness, and
  `git diff 8674b893 -- tools/govkit/steps/conf_pins_to_ledger.py` prints nothing.
  Red when: a `-2` row's down still names the predecessor, or a frozen byte moved.
- **AC5** — When the probe below runs at the tip over a scratch clone whose conf assigns the pin, the
  staged sets the table under "The arms" gives hold, for the fresh receipt and the predecessor one. At
  `8674b893` the walk's staged set and the rollback's were both empty, PINNED on node d on 2026-12-24.
  Red when: either walk leaves a path the `-2` image lists unstaged, or the rollback moves the
  predecessor's image.

  ```python
  # <scratch>/stage_probe.py <gov> <clone> fresh|pre — run_step_walk, commit, run_reverse_walk
  us = govkit.upgrade_steps                      # govkit imported from <gov>/tools/govkit
  row = [r for r in us.read_steps(gov, None, None) if r.id == "memory-tree/row-duplicate-pin-to-ledger-2"]
  us.run_step_walk(gov, clone, rp, json.loads(rp.read_text()), row)   # then git diff --cached --name-only
  us.run_reverse_walk(gov, clone, rp, json.loads(rp.read_text()), row) # then git diff --cached --name-status
  ```

  cost: the AC1 clone, reused; each walk about 2 seconds, PINNED the same run.
- **AC6** — When `upgrade_steps.derive_reverse_steps` is called in process over the tip with
  `memory-tree/row-duplicate-pin-to-ledger` recorded `applied` and `--to` the pin in
  `tools/govkit/fixtures/release-0/pin.txt`, it raises a `Refusal` naming the id, `[[retired]]` and
  `its down is owed`. With that id recorded `rolled-back`, it returns. And
  `grep -n "row-duplicate-pin-to-ledger" help/upgrade-steps.md` finds the refusal and its remedy under
  "Rolling back", while `grep -n "staged" help/upgrade-steps.md` finds the `up` and `down` case lines.
  Red when: the help page leaves the refusal or the cases' staging unstated, or the twin receipt is
  refused too, so the refusal is not keyed on the recorded state.
  cost: about 20 seconds, the introducing-commit read over gov's history, PINNED on node d on
  2026-12-24.
- **AC7** — When `python tools/govkit/upgrade_steps.py frozen` and `python tools/govkit/step_gate.py`
  run at the tip, each exits 0.
  Red when: a landed row's field or a program a landed row names moved, or an adopter-visible surface
  moved.
- **AC8** — When `grep -n '("conf_pins_home_dir.py", "up"' tools/govkit/selftest.py` runs, it prints
  nothing, and `grep -n '("conf_pins_to_ledger.py", "down")' tools/govkit/selftest.py` still prints
  that pair in `STEP_RUN_EXEMPT`.
  Red when: a pair the new arms run stays exempt, which the census prints as `stale`, or the down
  pair no arm runs comes out with them.
  permission: the census itself runs in the held govkit selftest, owed to the owner's typed
  `slow suites:`.
- **AC9** — When `grep -n "pin-to-ledger-2" tools/govkit/steps/conf_pins_home_dir.py` runs, the
  docstring names the image the up writes under the `-2` id and the down that restores only that
  image, with the between-landings reason.
  Red when: the docstring still says the down and the image are the predecessor's.

## 7. Gates

`step-rows-frozen` · `step-gate` · `govkit selftest` · `upgrade-walk` · `docs` · `kit epoch (shipped bytes move, the version moves)` · `memory hygiene` · `writing practice (records and units)` · `lexicon naming predicates` · `codebase-map gate coverage` · `codebase-map kit selftest` · `codebase-map adopter e2e` · `recall floor arms` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `adopt instructions selftest`

`govkit selftest` and `upgrade-walk` are held legs. Their red-first and green runs are owed to the
owner's typed `slow suites:`. Without that opt-in, the red-first observation is the direct probe of
AC1, AC2 and AC5 over a scratch clone, made at `8674b893` before the fix.

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 · `check_pin_successor_phases`, red at `8674b893` with the image at the predecessor's id, and in a copy with the `mkdir` moved after the predecessor's up · none
New arm: tools/govkit/selftest.py · covers AC5 · `check_pin_successor_staging`, red at `8674b893` with both staged sets empty · none
New arm: tools/govkit/selftest.py · covers AC6 · `check_retired_pin_rollback`, its refusal assertion red over the `rolled-back` twin receipt · none
New arm: tools/govkit/upgrade_walk.py · covers AC5 · the `up` and `down` cases' staging assertions, red at `8674b893` with no `-2` image in the up tree · none

## 8. Open questions

none

## 9. Revision log

- rev-1 · 2026-12-24 · initial draft.
- rev-2 · 2026-12-24 · §4 §7 · fold: "staged" is read as no listed path left with an unstaged change,
  and the registry's `[[retired]]` comment moves with the rows' down, so §7 names the leg whose guard
  that file trips, per 2026-12-24-build-TOOL-dKeyedImage-1-deviation-1,
  2026-12-24-build-TOOL-dKeyedImage-1-deviation-2.

## 10. Reuse audit

No existing seam fits beyond the frozen predecessor itself, which this unit extends rather than
copies: `tools/govkit/steps/conf_pins_to_ledger.py#cmd_up`, reached
through `conf_pins_home_dir.py#load_predecessor` with its id function swapped for one call. Its image
helpers, `tools/govkit/upgrade_steps.py#write_before_image` and `#write_from_before_image`, serve the
down. The precedent for an own-id `-2` image is `tools/govkit/steps/spawn_guard_pack.py`. The arms
extend `tools/govkit/selftest.py#check_step_rollback`'s in-process calls and the dSP-8 AC3 arm's clone
of gov, and the walk's existing `up` and `down` cases. No reuse scout record of dKeyedImage names this
unit, so the probe was a read of the review record's H1, M1 and M2 fixes and the code each names.

Recall terms used: before-image step id successor retired predecessor write_before_image write_from_before_image read_image_paths write_step_staged STEP_RUN_EXEMPT derive_reverse_steps spawn_guard_pack upgrade walk rollback staging
