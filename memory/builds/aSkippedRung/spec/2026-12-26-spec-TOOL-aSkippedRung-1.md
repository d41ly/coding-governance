# TOOL-aSkippedRung-1 — an upgrade step declares the kit it needs, and the walk owes it only where the receipt claims that kit

**Status:** CLOSED · rev-2 · 2026-12-27 · node a · Tier-2 · base 444ea8d9 · streams tooling · order 1

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-12-26-build-TOOL-aSkippedRung-1-1-acceptance-ledger.md](../build/2026-12-26-build-TOOL-aSkippedRung-1-1-acceptance-ledger.md) | log | — |
| [2026-12-26-build-TOOL-aSkippedRung-1-deviation-1.md](../build/2026-12-26-build-TOOL-aSkippedRung-1-deviation-1.md) | deviation | — |
| [2026-12-26-build-TOOL-aSkippedRung-1-deviation-2.md](../build/2026-12-26-build-TOOL-aSkippedRung-1-deviation-2.md) | deviation | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-1-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-1-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-2-spec-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-2-spec-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-3-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-3-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-4-builder.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-4-builder.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-5-prompt-writer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-5-prompt-writer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-6-reviewer.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-6-reviewer.md) | log | — |
| [2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md](../prompts/2026-12-26-prompt-TOOL-aSkippedRung-1-brief.md) | research | TOOL-aSkippedRung-2 |
| [2026-12-27-prompt-TOOL-aSkippedRung-1-1-prompt-writer.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-1-1-prompt-writer.md) | log | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-1-2-skeptic.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-1-2-skeptic.md) | log | — |
| [2026-12-27-prompt-TOOL-aSkippedRung-2-fold.md](../prompts/2026-12-27-prompt-TOOL-aSkippedRung-2-fold.md) | research | TOOL-aSkippedRung-2 |
| [2026-12-27-review-TOOL-aSkippedRung-1-diff-review-round1.md](../reviews/2026-12-27-review-TOOL-aSkippedRung-1-diff-review-round1.md) | diff-review | TOOL-aSkippedRung-2 |

<!-- /gen:spec-records -->

## 1. Goal

A default install holds `runtime` and not `unattended`, so its `govkit update --write` stops for ever at
`runtime/unattended-hooks-to-packs`, a step that moves hooks of the kit it does not have. This unit gives an upgrade
step row an optional `needs-kit` key. The walk and the rollback then owe the row only where the receipt claims that kit.

## 2. Scope (IN)

- **S1** — `needs-kit`, an optional key of the `[[upgrade]]` grammar: a registry entry id. `read_steps` refuses any other
  value, and `StepRow` carries it as its last field. It stays outside `FROZEN_FIELDS`. Observed by AC1 and AC2.
- **S2** — `test_step_owed(row, receipt)`, the one predicate, as §4 states it. Observed by AC3 and AC5.
- **S3** — `derive_pending_steps` returns only the owed rows, and a row it leaves out is not recorded. Observed by AC3.
- **S4** — `derive_reverse_steps` returns a row only where it is owed or the receipt records it `applied`. Observed by AC4.
- **S5** — `needs-kit = "unattended"` on `runtime/unattended-hooks-to-packs` and `runtime/resume-tick-to-runtime` in
  `tools/runtime/kit.toml`. No other byte of the two rows moves, and no other row gains the key. Observed by AC2 and AC5.
- **S6** — The plant `needs-kit` of `fixture walk`, and its row in `selftest.py#check_step_walk`. Observed by AC3 and AC4.
- **S7** — `selftest.py#check_needs_kit_rows`, the class arm over gov's real rows. Observed by AC6.
- **S8** — `upgrade_walk.py` walks only the rows release-0 owes, through S2's predicate (§8 F1). Observed by AC7.
- **S9** — The module docstring of `upgrade_steps.py`, `help/upgrade-steps.md` and `help/runtime.md` describe the key.
  Observed by AC8.

## 3. Non-goals (OUT)

- No new upgrade step, and no edit of a frozen program or row field.
- No change to how an attended step stops the walk. An adopter that claims `unattended` still stops at the first of the two
  whose witness does not hold.
- No inference of which kit a step concerns. The row declares it.
- The rollback of an attended step the receipt records `applied` stays as it is.
- No `needs-kit` on `runtime/node-salt-to-secret-ref`, `agent-cap/spawn-guard-to-roles-pack-2` or
  `roles/reviewers-to-gov-reviewer`. Their witnesses answer where another kit is absent (§4).
- No change to which packs gov wires.
- No run of the scratch default install end to end by the builder. The main loop runs it.
- No claim that the `upgrade-walk` leg turns green. S8 removes one cause of its red.

### Edges

none

## 4. Design

**The cause.** `derive_pending_steps` returns every row of every kit, whatever the target holds. The witness of the two
rows refuses where `unattended` is absent, so the walk goes on to the attended stop. Run by hand, the up refuses too.

**The key.** `STEP_KEYS` gains `needs-kit`. In `read_steps`, beside the `needs-target` test:

```python
needs_kit = d.get("needs-kit")
if "needs-kit" in d and (not isinstance(needs_kit, str) or needs_kit not in entry_ids):
    raise Refusal(f"{at} key needs-kit: '{needs_kit}' is not the id of a registry entry at {where}")
```

`entry_ids` is the set the reader already holds, from the registry of the revision it reads. `StepRow` gains
`needs_kit: str | None = None` after `reverted`, because callers build rows by position. The key says where a step is
owed and not what it does, so it stays mutable, as `needs-target` is.

**The predicate.**

```python
def test_step_owed(row: StepRow, receipt: dict) -> bool:
    kits = receipt.get("kits")
    return (row.needs_kit is None or receipt.get("mode") == "source"
            or not isinstance(kits, list) or row.needs_kit in kits)
```

| Receipt | A row naming `unattended` is |
|---|---|
| `"mode": "source"`, whatever its `kits` | owed: gov's own `kits` lags, and `check_gov_first` wants every row listed |
| holds no `kits` list | owed: it says nothing about what is installed |
| `kits` holds `unattended` | owed |
| `kits` lacks `unattended`, an empty list included | not owed |

The second line is what `govkit.py`'s read-only source branch needs, since it passes `prior or {}`.

**The two readers.** `derive_pending_steps` adds `and test_step_owed(r, receipt)` to its filter. Nothing is recorded, so an
adopter that installs the kit later has the row pending, and its witness then holds over the fresh layout.
`derive_reverse_steps` keeps a row only where its state reads `applied` or the row is owed, beside its present tests.
An adopter already stopped here holds a `failed` record for a step no up ever ran, and a rollback would stop at it for
ever. The record stays in the receipt, and nothing reads it as a stop.

**The class arm.** `check_needs_kit_rows(tmp)` in `selftest.py`:

1. It reads the rows with `read_steps(GOV_ROOT, None, None)`, the working tree, and keeps those with `needs_target`.
2. Its kits are `govkit.default_kits` over `load_registry(GOV_ROOT)`. No kit name is typed.
3. Its target is `build_target`'s repository on `main`, with a `deploy.toml` naming the install prefix and those kits.
   It copies in each `write` row of `planned_writes` that misses no answer, and writes a schema-4 receipt claiming those
   kits. All of it is committed, because the node-salt witness reads the policy file at the target's default branch.
4. For each row `test_step_owed` keeps, it runs the witness through `run_step_isolated` on
   `row._replace(needs_target=False)`, as the walk does. A witness REFUSES where its exit is not 0 and its `tail`, the
   stderr, is not empty. An answer of not applied exits 1 with nothing on stderr. The arm reds on each refusal, naming it.
5. Its liveness: the same call over the rows the predicate dropped must read at least one refusal, and an empty owed
   set or an empty dropped set is a FAIL. So the arm cannot pass on a judge that never reads a refusal.

**Observed on 2026-12-26**, node a, over such a target built by a scratch probe from this tree. PINNED to that date:

| Row | Exit | stderr | Reads |
|---|---|---|---|
| `runtime/unattended-hooks-to-packs` | 1 | `U1 witness refused · the target installs no unattended kit` | refuses |
| `runtime/resume-tick-to-runtime` | 1 | `U2 witness refused · the target installs no unattended kit` | refuses |
| `runtime/node-salt-to-secret-ref` | 0 | empty | applied |
| `roles/reviewers-to-gov-reviewer` | 0 | empty | applied |
| `agent-cap/spawn-guard-to-roles-pack-2` | 1 | empty | not applied, since the cheap target wires no pack |

With the target uncommitted, the node-salt row refused as well, hence the commit in step 3. The plan was
394 files (PINNED 2026-12-26), and the slowest of the five witnesses took 3.4 s (PINNED 2026-12-26).

What the arm cannot see, which its docstring states:

- a witness that prints its refusal on stdout, or answers not applied for a kit that is absent;
- a selection other than the default one;
- whether a not-applied answer would hold on a wired install, as the `agent-cap` row does on a real one;
- a row with `needs-target = false`.

It also reds on a witness that answers not applied and warns on stderr. That is loud, and no row does it today.

**The plant.** `fixture walk --plant needs-kit` gives the scratch registry an `[[entry]]` `demo` with an empty
descriptor, from commit A on, and gives `s2` both `needs-target = true` and `needs-kit = "demo"`. `render_fixture_row` and
`build_walk_target` each gain one keyword for it, and every other plant's bytes stay. It walks a target whose receipt
claims `other`, then one claiming `demo`, and reads the pending set in process for the remaining receipt shapes. It then
records `fx/s2` `failed` with `ATTENDED_STOP` in the first target and runs `FIXTURE_REVERSE_CHILD` toward A.

**The walk leg.** `upgrade_walk.py` walks an adopter whose `kits` line leaves `unattended` out on purpose. Its `up` case
reds each declared row the receipt does not read `applied`, so it would name the two rows for ever. After `ctx["rows"]` is
read, and where the run is not `--list`, the leg keeps the rows `us.test_step_owed` keeps over the receipt in `ctx["r0"]`.
It prints `not owed · <id> · release-0 claims no <kit>` for each row it drops.

### Inventory

- `test_step_owed` and `check_needs_kit_rows`, cell `py.function`. `lexicon.py --suggest` reads OK for both.
- The row key `needs-kit`, the field `needs_kit`, and the plant `needs-kit` in `WALK_PLANTS`.

### Files touched (estimate)

- S1 to S4, S6, S9: `tools/govkit/upgrade_steps.py`
- S5: `tools/runtime/kit.toml`
- S6, S7: `tools/govkit/selftest.py`
- S8: `tools/govkit/upgrade_walk.py`
- S9: `help/upgrade-steps.md`, `help/runtime.md`
- `memory/map/generated/symbols.json`, re-rendered from the changed sources. The pre-commit hook refuses a commit that
  leaves it stale.
- `memory/LIVE.md`, `memory/builds/aSkippedRung/README.md` and this spec, each moved only by the index generator, which
  the pre-commit hook runs and stages.
- This unit's deviation records, in the pass commit.

TOOL-aSkippedRung-2 edits another section of `help/runtime.md`, so the two build passes run one after the other, in
either order. `tools/govkit/refusal_join.py` does not move: its `BRANCH_PIN` is a floor, and S1 adds one branch above it.

### Bug classes

- `vacuous-selector-empty-population` — the class arm passes over no owed row unless it counts them, hence its step 5.
- `fixture-passes-by-finding-nothing` — a plant that asserts only that `fx/s2` is absent passes where nothing walked, so
  it asserts the other three steps applied as well.
- `fixture-inherits-ambient-machine-state` — the node-salt witness reads this node's keychain. It only reads, and the arm
  accepts both answers.
- `two-answers-to-one-question` — the walk, the rollback, the class arm and the walk leg ask one predicate.

### Alternatives rejected

- Retiring the two rows to successors. The frozen `[[retired]]` row `unattended/hook-files` names the first as its
  successor, and `read_retired` refuses a successor that is not live.
- Editing `steps/unattended_dissolve.py` to answer where the kit is absent. Three landed rows name it, so it is frozen.
- An arm that scans for a program resolving another kit's directory. It would hit the `agent-cap` and `roles` rows, which
  resolve other kits and are not defective.
- Recording a dropped row as `applied`. An adopter that installs the kit later would never walk it.

## 5. Production-readiness checklist

- security — no new write path, spawn or input. The reader is the rows' write boundary, and it denies an unknown value.
- perf / scale — one membership test per row. The class arm adds five witness spawns and one planned copy to a held
  suite, far inside the ceiling `tools/gate-legs.json` declares for it.
- error / empty / loading states — a receipt with no `kits` list keeps every row owed, and an empty list drops the two.
- observability — a dropped row is not in the pending count or the `would walk` lines. The page says so.
- risks — an adopter that holds the kit's files and lost its claim does not get the step. The receipt is the authority on
  what is installed for every other verb as well.
- testing — the criteria of §6 and the arms of §7.
- migration — additive: an absent key reads as before. `--to` a revision older than this unit reads rows with no key.
- user docs — `help/upgrade-steps.md` and `help/runtime.md`, S9.

## 6. Acceptance criteria

Every probe runs over a scratch repository. `C:/projects/sdr` is never written.

- **AC1** — When `python tools/govkit/upgrade_steps.py list` runs in the scratch gov of `selftest.py#build_steps_gov` over a
  row with `needs-kit = "nosuch"`, and again with `needs-kit = 3`, it exits 2 naming the file, `[[upgrade]] row 1` and
  `key needs-kit`. With `needs-kit = "other"`, an entry of that registry, it exits 0.
  Red when: an id no registry entry holds is accepted, so a typo drops a step in silence.
- **AC2** — When a branch of that scratch gov adds `needs-kit = "other"` to a landed row and
  `python tools/govkit/upgrade_steps.py frozen --base <main>` runs there, it exits 0 printing `0 problem(s)`. Over this
  branch once S5 is committed, the same verb prints `0 problem(s)`.
  Red when: the key joins `FROZEN_FIELDS`, or S5 moves another byte of the two rows.
  permission: the verb is the `step-rows-frozen` leg, which a role agent may not run, so the main loop observes it.
- **AC3** — When `python tools/govkit/upgrade_steps.py fixture walk --plant needs-kit` runs, it exits 0 with no
  `walk: FAILED`. Over the receipt claiming `other`, `fx/s1`, `fx/s3` and `fx/s4` are applied, `fx/s2` has no step line and
  no record, and the count line ends `stopped at none`. Over the receipt claiming `demo`, the walk stops at `fx/s2`.
  `fx/s2` is pending over a source-mode receipt with an empty `kits`, and over a receipt with no `kits`. It is the one
  pending row once `demo` joins the first target's `kits`.
  Red when: `test_step_owed` returns True always, tried in a scratch copy, where the first walk stops at `fx/s2`.
- **AC4** — In the same `--plant needs-kit` run, the reverse walk toward A over the first target, whose receipt records
  `fx/s2` `failed`, prints `stopped at none` and rolls back `fx/s4`, `fx/s3` and `fx/s1`. With the record `applied`,
  `derive_reverse_steps` still returns `fx/s2`.
  Red when: the reverse set keeps a `failed` row that is not owed, or drops an `applied` one.
- **AC5** — When a `python -c` probe over this tree filters `read_steps(root, None, None)` through `test_step_owed`, the only
  rows it drops are the two of S5 over a receipt claiming `govkit.default_kits`. It drops none over that list plus
  `unattended`, over `{"mode": "source", "kits": []}`, or over `{}`.
  Red when: either row lacks the key, or another row gains it.
- **AC6** — When `check_needs_kit_rows` is called directly, with `python -c` importing its module, every line it
  prints opens `ok`. With the two `needs-kit` lines taken out of a scratch copy's `tools/runtime/kit.toml`, it
  prints a `FAIL` line naming both rows and their refusals.
  Red when: a landed attended row whose witness refuses in a default install carries no key.
  cost: under two minutes. Two direct runs took 88 s and 77 s (PINNED 2026-12-26), each beside another probe on node a.
  No run on an idle node was measured. fixture: built by the arm, committed on `main`.
- **AC7** — When `grep -n 'test_step_owed' tools/govkit/upgrade_walk.py` runs, it prints the filter on `ctx["rows"]`, below
  the `read_steps` call and above `resolve_arm_rows`.
  Red when: the leg still grades a row its adopter does not owe.
  permission: the leg is a held suite, so its walk is observed only on the owner's typed opt-in.
- **AC8** — When `grep -n 'needs-kit' help/upgrade-steps.md help/runtime.md tools/govkit/upgrade_steps.py` runs, the first
  page says what the key is, that it is not frozen, that the walk leaves out a row whose kit the receipt does not claim,
  and what a rollback does with one. The second says the two steps are owed only with the unattended kit. The module
  docstring says the same as the first page.
  Red when: a page still says that every step row is walked.

## 7. Gates

`step-rows-frozen` · `govkit selfcheck` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `recall floor` · `recall floor arms` · `lexicon naming predicates` · `docs` · `help page commands` · `upgrade-walk`

`govkit selftest`, `policy fixtures`, `recall floor arms` and `upgrade-walk` are held suites. They run only on the owner's
typed opt-in, so the main loop observes each new arm RED and then GREEN by a direct run of the arm.

New arm: `tools/govkit/upgrade_steps.py` · covers AC3 AC4 · the plant `needs-kit` of `fixture walk`, RED with `test_step_owed` returning True always · none
New arm: `tools/govkit/selftest.py` · covers AC1 AC2 · two planted rows in `check_upgrade_steps`, an unknown entry and a non-string, RED with the refusal taken out, and one frozen case, RED with the key in `FROZEN_FIELDS` · none
New arm: `tools/govkit/selftest.py` · covers AC6 · `check_needs_kit_rows` over gov's real rows, RED with the two `needs-kit` lines taken out of a scratch copy · none

## 8. Open questions

- **F1 — Does the `upgrade-walk` leg's row filter land here?** The brief does not list `upgrade_walk.py`. Its release-0
  adopter leaves `unattended` out, and its `up` case reds every declared row the receipt does not read `applied`. At the
  base its walk cannot pass the first row at all. Options: (a) this unit adds the filter, one use of S2's predicate;
  (b) the leg stays, and a follow-up is filed, leaving a grader that contradicts the design. Recommendation: (a). It
  leaves no follow-up open and needs no dependency or surface.
  RESOLVED (agent, 2026-12-26, delegated): (a).
  options: (a) > (b) · pick: (a) · admitted-by: principle.p18

## 9. Revision log

- rev-1 · 2026-12-26 · initial draft, from the brief and the driver's two rulings on the predicate and the class arm.
- rev-2 · 2026-12-27 · §4 Files touched · AC6's cost · §7's leg line · folds two deviation records, with no design change:
  `2026-12-26-build-TOOL-aSkippedRung-1-deviation-1` (the records and generated files in the pass commit, of which
  `memory/map/generated/symbols.json` trips the guard of `recall floor`, so §7 names that leg),
  `2026-12-26-build-TOOL-aSkippedRung-1-deviation-2` (the class arm's measured cost).

## 10. Reuse audit

- The seam is the step reader itself: `tools/govkit/upgrade_steps.py#read_steps`, `StepRow`, `derive_pending_steps` and
  `derive_reverse_steps`, which TOOL-dSafePassage-2 and TOOL-dSafePassage-4 built. No reuse scout record names this
  unit, and no existing seam fits better: no reader of `needs-target` in the tree asks which kits a receipt claims. The
  arms reuse `run_step_isolated`, `default_kits`, `planned_writes`, `build_target`, `run_fixture_child` and
  `FIXTURE_REVERSE_CHILD`.
- Recall terms used: `--terms "upgrade step pending walk receipt kits needs-target attended witness refuses rollback StepRow
  frozen derive_pending_steps"`, asked as "how does the update walk decide which upgrade steps an adopter owes when a kit
  is not installed". It returned TOOL-dSafePassage-2 as the walk's design, and no record of a step conditioned on a kit.
