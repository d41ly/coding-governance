# TOOL-dFurnishedOrders-48 — the fifth spec audit's 26 govkit, parity-arm, guard and ratchet minors: the ratchet's own predicate and a landing re-stamp, two tool-root answers, one environment strip, isolated DEAD PROBE clauses, a guard derived from the registry, homes from the receipt, and a deploy descriptor refused at its boundary

**Status:** CLOSED · rev-7 · 2026-12-23 · node d · Tier-2 · base e8b9b07c · streams tooling · order 27 · advances TOOL-dFurnishedOrders-21

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-27-build-TOOL-dFurnishedOrders-47-round5-fix-return.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-47-round5-fix-return.md) | research | TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-49 |
| [2026-10-27-build-TOOL-dFurnishedOrders-48-deviation-481.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-48-deviation-481.md) | deviation | — |
| [2026-10-27-build-TOOL-dFurnishedOrders-48-deviation-482.md](../build/2026-10-27-build-TOOL-dFurnishedOrders-48-deviation-482.md) | deviation | — |
| [2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-1-agent-ledger.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-build-TOOL-dFurnishedOrders-48-deviation-483.md](../build/2026-10-28-build-TOOL-dFurnishedOrders-48-deviation-483.md) | deviation | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-48-1-acceptance-ledger.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-48-1-acceptance-ledger.md) | journal | — |
| [2026-12-23-build-TOOL-dFurnishedOrders-48-red-fix-31.md](../build/2026-12-23-build-TOOL-dFurnishedOrders-48-red-fix-31.md) | red-fix | — |
| [2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md](../build/2026-12-24-build-TOOL-dFurnishedOrders-1-runlog-f4d57a71.md) | log | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 TOOL-dFurnishedOrders-72 TOOL-dFurnishedOrders-73 |
| [2026-10-27-prompt-TOOL-dFurnishedOrders-47-round5-fix-brief.md](../prompts/2026-10-27-prompt-TOOL-dFurnishedOrders-47-round5-fix-brief.md) | research | TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-49 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-crosscheck.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 |
| [2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md](../prompts/2026-10-28-prompt-TOOL-dFurnishedOrders-1-parents-reground.md) | research | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-58 |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-48-1-prompt-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-48-1-prompt-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-48-2-spec-writer.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-48-2-spec-writer.md) | log | — |
| [2026-12-23-prompt-TOOL-dFurnishedOrders-48-landed-arms.md](../prompts/2026-12-23-prompt-TOOL-dFurnishedOrders-48-landed-arms.md) | research | TOOL-dFurnishedOrders-49 |
| [2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md](../reviews/2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md) | spec-audit | TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-49 |
| [2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md](../reviews/2026-12-24-review-TOOL-dFurnishedOrders-1-closing-diff-review-round1.md) | diff-review | TOOL-dFurnishedOrders-1 TOOL-dFurnishedOrders-2 TOOL-dFurnishedOrders-3 TOOL-dFurnishedOrders-4 TOOL-dFurnishedOrders-5 TOOL-dFurnishedOrders-6 TOOL-dFurnishedOrders-7 TOOL-dFurnishedOrders-8 TOOL-dFurnishedOrders-9 TOOL-dFurnishedOrders-10 TOOL-dFurnishedOrders-11 TOOL-dFurnishedOrders-12 TOOL-dFurnishedOrders-13 TOOL-dFurnishedOrders-14 TOOL-dFurnishedOrders-15 TOOL-dFurnishedOrders-16 TOOL-dFurnishedOrders-17 TOOL-dFurnishedOrders-18 TOOL-dFurnishedOrders-19 TOOL-dFurnishedOrders-20 TOOL-dFurnishedOrders-22 TOOL-dFurnishedOrders-23 TOOL-dFurnishedOrders-24 TOOL-dFurnishedOrders-25 TOOL-dFurnishedOrders-26 TOOL-dFurnishedOrders-27 TOOL-dFurnishedOrders-28 TOOL-dFurnishedOrders-29 TOOL-dFurnishedOrders-30 TOOL-dFurnishedOrders-31 TOOL-dFurnishedOrders-32 TOOL-dFurnishedOrders-33 TOOL-dFurnishedOrders-34 TOOL-dFurnishedOrders-35 TOOL-dFurnishedOrders-36 TOOL-dFurnishedOrders-37 TOOL-dFurnishedOrders-38 TOOL-dFurnishedOrders-39 TOOL-dFurnishedOrders-40 TOOL-dFurnishedOrders-41 TOOL-dFurnishedOrders-42 TOOL-dFurnishedOrders-43 TOOL-dFurnishedOrders-44 TOOL-dFurnishedOrders-45 TOOL-dFurnishedOrders-46 TOOL-dFurnishedOrders-47 TOOL-dFurnishedOrders-49 TOOL-dFurnishedOrders-50 TOOL-dFurnishedOrders-51 TOOL-dFurnishedOrders-52 TOOL-dFurnishedOrders-53 TOOL-dFurnishedOrders-54 TOOL-dFurnishedOrders-55 TOOL-dFurnishedOrders-56 TOOL-dFurnishedOrders-57 TOOL-dFurnishedOrders-58 TOOL-dFurnishedOrders-59 TOOL-dFurnishedOrders-60 TOOL-dFurnishedOrders-61 TOOL-dFurnishedOrders-63 |

<!-- /gen:spec-records -->

## 1. Goal

The spec audit of the round-4 promotions
(`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-43-spec-audit-round1.md`)
confirmed 21 MEDIUM and 11 LOW findings beside its one HIGH, which takes `TOOL-dFurnishedOrders-47`.
BUILD-METHOD M4 batches the minors. They split into two disjoint write sets by M6 (§4 "Why two units"):
this unit takes the 26 that land on the govkit step, unit 44's arm, the `govkit selftest` guard and
the kickoff ratchet. `TOOL-dFurnishedOrders-49` takes the other 6. Each report id is named once below
and closed by its own scope item. Ids the report merged into one item still take one scope item each.

| Report item | Report id | Severity | Lands on | Scope item |
|---|---|---|---|---|
| M1 | 1 | MEDIUM | unit 46 AC1 | S1 |
| M1 | 12 | MEDIUM | unit 46 AC1 | S2 |
| M10 | 23 | MEDIUM | unit 46 S1, §4 Rollout, AC1 | S3 |
| M2 | 2 | MEDIUM | unit 45 S7, AC6 | S4 |
| M2 | 31 | MEDIUM | unit 45 S7 | S5 |
| M3 | 3 | MEDIUM | unit 45 S4, S7, AC3 | S6 |
| M3 | 19 | MEDIUM | unit 45 S4; unit 43 S1 | S7 |
| M3 | 24 | MEDIUM | unit 45 S4, S7 | S8 |
| M3 | 30 | MEDIUM | unit 45 S4, AC3 | S9 |
| M4 | 4 | MEDIUM | unit 44 S3, AC2 | S10 |
| M4 | 15 | MEDIUM | unit 44 AC2 | S11 |
| L1 | 34 | LOW | unit 44 S3, AC2 | S12 |
| L2 | 5 | LOW | unit 44 S3 | S13 |
| M5 | 9 | MEDIUM | unit 46 S8 | S14 |
| M5 | 35 | MEDIUM | unit 46 S8, AC8 | S15 |
| L5 | 21 | LOW | unit 46 S8, AC8 | S16 |
| M6 | 11 | MEDIUM | unit 46 S8, AC8 | S17 |
| L6 | 28 | LOW | unit 46 S8 | S18 |
| M7 | 13 | MEDIUM | unit 45 AC5 | S19 |
| M7 | 22 | MEDIUM | unit 45 AC5 | S20 |
| M8 | 14 | MEDIUM | unit 43 S1, S2 | S21 |
| M9 | 17 | MEDIUM | unit 43 S1, §4; unit 44 §4 | S22 |
| M11 | 25 | MEDIUM | units 43, 44 and 45 §7 | S23 |
| M12 | 33 | MEDIUM | unit 43 S2, AC2 | S24 |
| M13 | 32 | MEDIUM | unit 45 S8, AC7 | S25 |
| L8 | 18 | LOW | unit 45 S8 | S26 |

## 2. Scope (IN)

Each item is read against `a8c03114cd`, where units 40 to 47 are landed. "Held" means the item stands
there, so the pass owes its observation alone; "Left" names what is still to build. No ledger of units
43 to 46 owes an answer: each criterion an item once called wrong was restated before its unit was built,
or reads true as that unit's ledger answers it.

- **S1** — id 1. The ratchet's own predicate, not the stamp's ancestry. Held: unit 46 AC1 as built reads
  the commit that moved the stamp, and no landed criterion reads the ancestry of the `last-audit:` sha. The
  predicate is C5's of `skills/session-kickoff/manifest-check.sh`: W, the newest commit since the
  `last-audit:` sha that touches a watched path, is an ancestor of or equal to S, the newest commit since it
  that moved the stamp. A bundled re-stamp names its commit's parent, so `merge-base --is-ancestor W
  <last-audit sha>` reds on a tree C5 accepts. The pass owes the observation alone, over its own commit.
  Observed by AC1.
- **S2** — id 12. The paths from the line that owns them. Held: `splitspecs` of the same checker takes the
  whole `watch:` line of `memory/guides/SESSION-KICKOFF.md`, split on `;` and trimmed, and no landed
  criterion types a subset of it. The pass owes the observation alone. Observed by AC1.
- **S3** — id 23. The re-stamp owed after the lander's mint. Left, for the pass: S14 to S18 write
  `tools/gate-legs.json`, a watched path, so that commit re-stamps the `last-audit:` line, as the staged leg
  of the checker requires, the file's claims on the gate manifest read again. Left, for the close alone: the
  lander's mint moves the version marker of a watched kit file and does not re-stamp
  (`tools/push-main.sh#run_minter`), so the main loop re-stamps on the prepared merge after the last
  `push-main.sh --prepare` whose mint moved a watched path, as `263d31d595` did for dGroundRules.
  Observed by AC1 and AC2.
- **S4** — id 2. Two answers come back two ways. Held by unit 41 S5:
  `derive_tool_root(root, tracked=True)` of `tools/govkit/govkit.py` returns `None` where the index lists no
  copy at depth 0 to 2 and refuses on more than one, and no caller parses a message. Left: that refusal
  counts the copies and names none. The pass appends each copy's path, relative to `root`, after the words it
  prints today, which two landed checks match. Observed by AC3.
- **S5** — id 31. The none case falls through. Held by unit 41 S5: given `None` the step takes the receipt
  and `kit.toml` rules, and given the refusal it exits 1 with the refusal's words before any scan, so S4's
  paths reach the reader with no edit here. The pass owes the observation alone. Observed by AC3.
- **S6** — id 3. The strip sits at the seam every child shares. Held by unit 45 S4: the step's `main` clears
  every `GIT_` variable from `os.environ` before it reads the target, a superset of `GIT_ENV_LEAKS`, so
  govkit's `git()`, which passes no environment, inherits a clean one. The pass owes the observation alone.
  Observed by AC4.
- **S7** — id 19. The gov pool is read clean too. Held by the same strip: `resolve_entry` reaches
  `tracked(gov_root)` through `resolve_rule_pool` in the process `main` cleaned. The pass owes the
  observation alone. Observed by AC4.
- **S8** — id 24. No answer outlives a leaked variable. Held: `derive_tool_root` keeps no cache since
  `TOOL-dSafePassage-89`, and the strip runs before its first call. The pass owes the observation alone.
  Observed by AC4.
- **S9** — id 30. Fixtures that can tell. Held: `check_retired_args_step` of `tools/govkit/selftest.py` has
  fixture (a), a target tracking `tools/govkit/registry.toml` while `GIT_INDEX_FILE` names the index of a
  repository tracking none. Left: fixture (b), a receipt target while `GIT_DIR` names a second scratch
  repository. The pass adds it, and it must give the exit and the output the target gives without the
  variable. Observed by AC4.
- **S10** — id 4. Each DEAD PROBE clause can fire alone. Held: the three clauses of `scan_home_parity` each
  print a sentence of their own, and those sentences stay. Left: the moved-home clause counts memory-recall,
  whose override always moves it, so it stays silent when no other kit moved; and a receipt with no row fires
  all three. The pass leaves memory-recall out of the moved set, and reads the moved-home and the
  memory-recall clause only where a row was compared. Observed by AC5.
- **S11** — id 15. One case per clause. `check_receipt_home_parity` feeds its one receipt back in three
  cases and accepts any DEAD PROBE line. Left: each case expects exactly one, the clause named here, and the
  first case keeps memory-recall's rows, which it leaves out today:
  - a receipt copy holding no row of any moved kit other than memory-recall, the override kept: `no
    compared kit landed anywhere but under gov's own directory name`;
  - the whole receipt read with a deploy descriptor that has no `kit.memory-recall.kit`: `not its per-kit
    override`. It needs no second `apply`;
  - a receipt copy holding no row: `no receipt row was compared`.

  Observed by AC5.
- **S12** — id 34. The moved set is derived, not named. Held in `scan_home_parity`, which reads it from the
  receipt's engine rows. Left: S11's first case takes the kits it leaves out from that set, where today's case
  picks its rows by a path test of its own. A kit that moves later leaves the clause isolated. Observed by AC5.
- **S13** — id 5. The literal. Held: the memory-recall clause compares the answer with the one-element list
  `["scripts/recall"]`. The pass owes the observation alone. Observed by AC5.
- **S14** — id 9. The guard is held to the registry. Held: unit 46 S8 put every `descriptor` outside
  `{prefix}/govkit/` that the `govkit selftest` guard lacked on that leg's one declaration, its
  `[[exempt_leg]]` row in `tools/govkit/registry.toml`, which `python tools/run-gates/leg_factory.py --write`
  renders into `tools/gate-legs.json`. Left: nothing reads the registry again, so a kit added later falls
  outside unseen. S16 derives those keys on each run. Observed by AC6.
- **S15** — id 35. Compared against the live keys. Left with S16, which reads the registry and the rendered
  manifest on each run, so an entry whose descriptor lies outside the guard reds. Observed by AC6.
- **S16** — id 21. A standing check, run by the bar. Held: `check_selftest_guard_inputs` grades the guard
  through `derive_guard_misses`, which applies the runner's own trip rule, over the literal joins of the
  suite and the modules it loaded. Left: the paths `apply --all` reads through the registry, which neither
  reading sees. The pass adds `derive_apply_inputs(gov_root, reg)` to `tools/govkit/selftest.py`: the paths of
  S14, S17 and S18, an entry of `reg` that `read_shipped_descriptors` does not return still giving its
  `descriptor`. `check_selftest_guard_inputs` joins that set to the two it passes `derive_guard_misses`,
  prints `guard coverage: <n> path(s) required, <m> uncovered` for it, and fails as `DEAD PROBE` when `n` is
  0. No second arm and no second cover rule is built (§8 F8). Observed by AC6.
- **S17** — id 11. The adopters `apply` runs. Left, whole: the set holds the home directory
  `{prefix}/<home>/` of every non-flat entry `resolve_selection` answers for `--all`, which covers its
  adopter scripts and render templates. The declaration of S14 gains a row for each the guard lacks, and
  `--write` renders them. The exact rows under those directories stay, since
  `TOOL-dFurnishedOrders-50` S1 takes some of the directories out again. The staged break of
  `check_selftest_guard_inputs` cuts two exact rows and expects two misses, which the new rows would hide, so
  it cuts the drift-audit and run-gates directory rows too. Observed by AC6.
- **S18** — id 28. The flat sources `apply` reads. Left, whole: for every flat entry `--all` selects, the set
  holds each `src` among `resolve_entry`'s survivors under `canonical_ctx`. The declaration gains an exact
  row for each the guard lacks. Observed by AC6.
- **S19** — id 13. The descriptor read in its landed shape. Held: the step unpacks `descs[eid]` or takes its
  element `[0]`, and unit 45 AC5's grep prints nothing. That grep sees an index on the call itself and never
  one on a name bound from it, which is the shape the step has. The pass owes one observation the grep cannot
  make, an `ast` walk over `tools/govkit/` that flags an entry of such a name read by a string key or by
  `.get(`. Observed by AC7.
- **S20** — id 22. The two-step misuse is caught. Held: no file does it. S19's walk follows every name a file
  binds from `read_shipped_descriptors(...)` and flags `descs[eid]["home"]` and `descs[eid].get("home")`, its
  two planted lines. The one-line form is the grep's. The pass owes the observation alone. Observed by AC7.
- **S21** — id 14. govkit's synthesized kit is skipped. Left, whole: `apply` writes an `attributes` row whose
  `kit` is `(govkit)`, and over a real receipt the scan line ends `no gov descriptor: (govkit)`. The pass
  makes `derive_receipt_homes` enter no key for it, so the line has no clause for it, while any other kit gov
  has no descriptor for is still named (unit 41 S10). Observed by AC8.
- **S22** — id 17. Homes come from what the receipt recorded. Left, whole: `derive_receipt_homes(gov_root,
  target, receipt, deploy)` reads a receipt row's `kit` alone and answers the image of gov's home under the
  current rules, so a layout an older gov laid down answers no home. The pass makes it take a kit's homes from
  that kit's rows of role `engine` or `project-owned` whose `source`, resolved by `resolve_prefix_token`
  against gov's tool root, lies under gov's home `H` of the kit and whose `path` ends in `/<rel>`, `rel`
  being the source after `H/`. The landed walk moves into `derive_rule_homes`, which takes the same four
  arguments and the roles whose survivors count. It answers in two cases: the `project-owned` image is added
  for a kit whose homes come from its rows and that has no `project-owned` row, and the whole image stands for
  a kit no row of which gives a home (§8 F7). The guards against the target's root, the kit's prefix and a
  directory the target lacks apply once, to the union, and `target_context` still grades every receipt kit, a
  flat one included. `derive_withheld_suites` takes the homes it is handed and does not change.
  `scan_home_parity` compares the receipt with the `engine` image of `derive_rule_homes`, so it still grades a
  derivation and never the receipt with itself.
  **Readers:** by name: `derive_call_sites` of the step, and `run_receipt_homes` of the suite, which
  `check_retired_args_step` and `scan_home_parity` call. by value: `derive_withheld_suites`, and the suite
  homes and the scan line of `derive_call_sites`. Observed by AC9.
- **S23** — id 25. Staged breaks run current bytecode. Left, at the close: the RED-first observation of
  `check_retired_args_step` (units 43 and 45 and this one), `check_receipt_home_parity` with
  `scan_home_parity` and `scan_apply_outcome` (units 44 and 47 and this one) and `check_selftest_guard_inputs`
  (this one). Before each staged run it erases `tools/govkit/__pycache__` and
  `tools/govkit/steps/__pycache__` and runs Python with `-B`, and it records each RED beside the check its
  break targets, as `memory/gotchas/staged-break-runs-stale-bytecode.md` requires. Observed by AC10.
- **S24** — id 33. Each guard has a failing case. Held for the no-directory guard: with it taken out, the
  `[dFO-43 AC2]` check of `check_retired_args_step` fails on agent-cap and playbook-render. Left: with the
  prefix guard taken out every check of that arm still passes. The pass adds the case AC11 states, a receipt
  row that puts a non-flat kit's home at the prefix, which reaches the guard once S22 reads rows. Observed by
  AC11.
- **S25** — id 32. The boundary refuses every shape it dereferences. Held by unit 45 S8: `target_context` of
  `tools/govkit/upgrade_steps.py` refuses a `kit` or `kit.<eid>` that is no table. Left: a `prefix` or
  `kit.<eid>.prefix` that is no string, and an `answers` that is no table, still raise out of it. The
  pass makes it refuse them there, naming the descriptor and the key as the landed branch does. The pass also
  makes `load_toml` of `tools/govkit/govkit.py` turn `UnicodeDecodeError` and `OSError` into a `Refusal`
  naming the file. A UTF-16 descriptor stops `apply` with a traceback today, and the step with a message that names no
  file. Observed by AC12.
- **S26** — id 18. One guard, at the boundary. Held: the step has no shape check of its own, its
  `derive_call_sites` turns govkit's `Refusal` into the exit 1 of `main` before any scan, and `apply` and
  `plan` exit 2 on the same words. S25's refusals take that route with no edit here, so the pass owes the
  observation alone. Observed by AC12.

## 3. Non-goals (OUT)

- The HIGH finding of the same report: `TOOL-dFurnishedOrders-47`.
- The 6 other minors: `TOOL-dFurnishedOrders-49`.
- Rewording the spec text of units 43 to 46, or their ledgers. Each item states the built tree's end state.
- Performing the landing re-stamp S3 leaves to the close. It is the main loop's act on the prepared merge,
  after this unit's pass.
- A `kit.<eid>.kit` that is no string, which `target_context` derives past without raising:
  `TOOL-dFurnishedOrders-52` S18.
- The report's left-shift gates (the spec-lint rules, the checklist entries and a lander refusal of a
  merge that reds C5). No clause of this build names them. S16's check is the gate M5 names.

### Edges

- **consumes-from** `TOOL-dFurnishedOrders-43` — `derive_receipt_homes`, its S1 walk and its S2 guards, which S21, S22 and S24 settle (ids 14, 17, 33)
- **consumes-from** `TOOL-dFurnishedOrders-44` — the parity arm's S3 clauses, its AC2 and its compare, which S10 to S13 and S22 settle (ids 4, 15, 34, 5, 17)
- **consumes-from** `TOOL-dFurnishedOrders-45` — S4's environment, S7's tracked search, S8's shape guard and AC3, AC5, AC6 and AC7, which S4 to S9, S19, S20, S25 and S26 settle (ids 2, 31, 3, 19, 24, 30, 13, 22, 32, 18)
- **consumes-from** `TOOL-dFurnishedOrders-46` — S1's re-stamp, AC1, S8's guard rows and AC8, which S1 to S3 and S14 to S18 settle (ids 1, 12, 23, 9, 35, 21, 11, 28)
- **consumes-from** `TOOL-dFurnishedOrders-47` — the parity arm's receipt-alone outcome rule, under which S11's cases and S22's compare run their `apply --all` (ids 4, 15, 17, 34)
- **consumes-from** external — TOOL-dWitnessedBar-11's `leg_factory.py` and the `govkit selftest` `[[exempt_leg]]` declaration S14's guard is rendered from, both landed
- **hands-off** `TOOL-dFurnishedOrders-50` — S17's home rows and S16's guard arm, whose required set and reach unit 50 S1 to S5 settle (id 17 of the sixth audit)
- **hands-off** `TOOL-dFurnishedOrders-52` — AC1, AC5, AC10, AC12, S16, S22, S25 and the write set, which unit 52 S1 to S7, S16 to S18, S21 and S26 settle (ids 1, 20, 28, 10, 2, 7, 23, 12, 18, 29, 11, 21 of the sixth audit)
- **hands-off** `TOOL-dFurnishedOrders-58` — S14, S17 and S18's guard rows, the `dispatch` key and AC10's read, whose landing commit, union read and real ledger rows unit 58 S25, S11 to S13 and S10 settle (ids 22, 7, 15, 34 and 13 of the seventh audit)
- **hands-off** `TOOL-dFurnishedOrders-61` — S25's shapes in `target_context` and S26's step route, which unit 61 S12 keeps standing through one check (id 18 of the ninth audit)

## 4. Design

### Why two units

M6 admits two batch units when their write sets are disjoint by all three of its clauses, and these
minors split that way:

- **Clause 1.** This unit writes the files of "Files touched". Unit 49 writes
  `tools/run-gates/selftest-budgets.txt` and `tools/roles/adopt-roles.test.sh`. No path but a generated
  one is in both. Unit 49 writes no path on the `watch:` line, so the batch's one watched edit, and its
  re-stamp, is this unit's.
- **Clause 2.** Neither reads a file the other writes as a contract or an acceptance input. Unit 49's
  criteria read the budget row, the gate-run windows, the roles suite, unit 46's spec and the pass commits
  of units 45 and 46. This unit's criteria read none of them.
- **Clause 3.** Neither touches `memory/DECISIONS.md`, a backlog shard, the run-state file or a
  generated index with its generator. Unit 49 S2 reads the run-state file's dispatch rows and writes
  none.

Why not three or more units: S14 to S18's check lives in `tools/govkit/selftest.py` beside S10 to S13
and S22, and its guard rows, rendered into `tools/gate-legs.json`, are the batch's one watched edit,
which S3's re-stamp follows. So those items cannot leave this unit without breaking clause 1 or clause 2.

### How an item closes

Each item states the built tree's end state. The pass builds what reads "Left" in §2 and observes what
reads "Held".

### The step's entry and reads, after this unit

```
entry          := main deletes every GIT_ name from os.environ                      held, S6 S7 S8
tool root      := derive_tool_root(target, tracked=True)                            held, S4 S5
                  None -> receipt and kit.toml rules
                  Refusal (>1) -> exit 1, the refusal naming each copy               S4
deploy, ctx    := load_deploy / target_context, on a receipt target, before any scan
                  Refusal -> exit 1 naming the file or the key                       held, S26
                  raised for each shape of S25 too                                   S25
homes          := derive_receipt_homes(gov_root, target, receipt, deploy)
                  kit "(govkit)"                          -> no key, no clause       S21
                  engine and project-owned rows, source under H, path ends /<rel>    S22
                  + derive_rule_homes' project-owned image, where the kit has no such row   S22
                  no home from any row                    -> derive_rule_homes' whole image  S22 F7
                  root, prefix and absent-directory guards over the union            S22 S24
withheld       := derive_withheld_suites(..., homes, ...)                            held
```

### The parity arm's clauses, after this unit

```
seen   := receipt engine pairs; want := derive_rule_homes(...) engine image          S22
moved  := {kit != memory-recall : seen[kit] != {"<prefix>/<last segment of H>"}}     S10 S12
rows compared == 0  -> "DEAD PROBE: no receipt row was compared", and no other clause is read   S10
moved empty         -> "DEAD PROBE: no compared kit landed anywhere but under gov's own directory name"
want["memory-recall"] != ["scripts/recall"]
                    -> "DEAD PROBE: memory-recall answers <list>, not its per-kit override"     held, S13
```

### The guard check, after this unit

```
derive_apply_inputs(gov_root, reg) :=
            {reg descriptor keys outside {prefix}/govkit/}                         S14 S15
          | {"{prefix}/<home>/" : non-flat entry --all selects}                    S17
          | {survivor src : flat entry --all selects}                              S18
check_selftest_guard_inputs, as landed:
  misses := derive_guard_misses(literal joins | loaded modules | derive_apply_inputs(...), guard)
  print "guard coverage: <n> path(s) required, <m> uncovered";  n == 0 -> DEAD PROBE  S16
```

What it does not check: a path that names nothing in gov, which `derive_guard_misses` skips, so a registry
entry whose descriptor is missing is `govkit selfcheck`'s to red; an entry `--all` leaves out, but for its
descriptor; and whether a path it requires moves the verdict.

### What the guard costs

S17 makes an edit under any non-flat kit's directory select `govkit selftest` on a scoped bar. That
leg's worst retained reading is 1065 s, PINNED in its row of `tools/run-gates/selftest-budgets.txt`. It is
the price of a guard that sees what its arms read, and the alternative left a gap the report confirmed
twice (§8 F2).

### Inventory

Minted: `derive_rule_homes`, the step's moved walk, and `derive_apply_inputs`, the suite's required set.
`derive` is a VERBS member of `.lexicon.conf`. The one new printed token is `guard coverage:`. No flag, key
or file.

### Migration

None: the steps have never run, and `derive_tool_root` answers and refuses as it did, with more words.

### Rollout

Live at landing, at order 27, after every unit it lands on and beside unit 49. The pass moves no version
line: the registry ships with the playbook-render kit, and the lander mints what a landing owes. This pass
bundles its own re-stamp with its `tools/gate-legs.json` commit, and the landing re-stamp follows the prepared merge (S3).

### Files touched (estimate)

- `tools/govkit/steps/retired_dispatch_args.py`
- `tools/govkit/selftest.py`
- `tools/govkit/govkit.py`
- `tools/govkit/upgrade_steps.py`
- `tools/govkit/registry.toml`
- `tools/gate-legs.json` (rendered by `leg_factory.py --write`)
- `memory/guides/SESSION-KICKOFF.md`

The pass also writes its own ledger and records, and the generated symbols render its two new functions move.

### Alternatives rejected

- **Record the guard's gaps in unit 44 §4 (ids 11, 28).** It leaves an adopter or flat-source edit
  that changes the arm unselected on a scoped bar, the class `TOOL-aCollapsedScan-11` and
  `TOOL-dRedressedBar-16` record twice before.
- **Pass `env=` from govkit's `git()` (S6).** Every govkit caller would gain the strip, a behaviour
  change outside this build's step. The entry strip reaches every in-process child of the one process
  this build adds.
- **A `Refusal` subclass per case (S4).** It works, but a caller that catches `Refusal` broadly would
  still swallow the none case. A `None` return makes the none case a value the step must branch on.
- **A wider grep in place of the walk (S19, S20).** It cannot follow a bound name, which is the misuse the
  report's id 22 names.

## 5. Production-readiness checklist

- security — unit 45's strip keeps a hook's leaked git variables out of every git child of the step, and
  S9 holds it for `GIT_DIR`. S25 refuses a malformed target descriptor at the boundary its docstring names.
- perf / scale — S16 is one registry read and one `resolve_entry` per selected flat entry. S11 adds no
  `apply`. S17 widens `govkit selftest`'s selection (§4 "What the guard costs").
- error / empty / loading states — S4's refusal names each copy. S25 names the file and key. S16 fails as
  DEAD PROBE on an empty required set.
- observability — S10's one clause per case, S16's coverage line and S21's silent skip.
- risks — S22 changes what unit 44's arm compares, and AC5 and AC9 observe the arm on the untouched run.
  S17's and S18's rows make a live spec that touches one of those files owe `govkit selftest`: a scratch
  render over `a8c03114cd` with every missing row added put the `spec tokens` leg red on specs of other
  builds, which `TOOL-dFurnishedOrders-50` disposes of one order later, before the close's one bar.
- testing — AC1 to AC12 by probes and fixtures; the arms of §7 at the close.
- migration — none.
- user docs — none: the step's printed lines are what the walk shows.

## 6. Acceptance criteria

- **AC1** — When `python -c` reads the `last-audit:` sha and the whole `watch:` line from
  `memory/guides/SESSION-KICKOFF.md` on this unit's branch once its commit exists, computes W with `git
  rev-list -1 <sha>..HEAD --` over every path that line names and S with `git log -1 --format=%H
  -G'^last-audit:'` over the same range, W and S are both this unit's commit and `git merge-base
  --is-ancestor W S` exits 0, while `git merge-base --is-ancestor W <sha>` exits 1.
  Red when: the render lands without its re-stamp, or the stamp sha's ancestry or a typed subset of the
  paths stands in for C5. Before the pass W is another commit. It observes S1 and S2, which are held, over
  S3's re-stamp.
- **AC2** — When `bash skills/session-kickoff/manifest-check.sh` runs on the prepared merge the last
  `push-main.sh --prepare` writes, after the re-stamp S3 leaves to the close, it prints no line holding
  `watched files changed since last-audit`.
  Red when: the lander's mint moves a watched path after the build's last re-stamp.
  permission: observed by the main loop at landing. The command is the `kickoff-manifest ratchet` leg's
  argv, which a builder role does not run, and AC1 is this pass's evidence.
  cost: observed after the close, not inside this pass.
- **AC3** — When `python -c` imports `govkit` and calls `derive_tool_root(t, tracked=True)` on three
  scratch targets, it returns `None` for one tracking no registry and `tools` for one tracking
  `tools/govkit/registry.toml`. For one tracking both `<target>/a/govkit/registry.toml` and
  `<target>/b/govkit/registry.toml` it raises `Refusal` naming the path of each, relative
  to the target. `witness <t> checklist` over the first target, given a receipt and one adopter
  call site, exits 1 naming that call site with a scan line, and over the third it exits 1 naming both copies
  with none.
  Red when: zero and two candidates come back as one answer, or the refusal gives a count and no path, as at
  `a8c03114cd`. Its other cases observe S4 and S5, which are held.
  fixture: three scratch targets under `%TEMP%`, built by the pass.
- **AC4** — When `witness <t> checklist` runs in two cases, each gives the same exit, the same hit and the
  same scan line as without the variable: (a) over a target tracking `tools/govkit/registry.toml` beside one
  adopter call site, with `GIT_INDEX_FILE` naming the index of a scratch repository tracking none; (b) over a
  receipt target with one adopter call site, with `GIT_DIR` naming a second scratch repository. And `git grep
  -n "GIT_DIR" -- tools/govkit/selftest.py` prints the arm's case (b).
  Red when: a git child of the step or of govkit reads another repository's index or store. The grep prints
  nothing before S9 is built; both cases observe S6 to S8, which are held.
  fixture: two targets and two foreign repositories under `%TEMP%`.
- **AC5** — When the pass's probe feeds `scan_home_parity` S11's three cases at prefix `scripts`, each prints
  exactly one DEAD PROBE line, the clause S11 gives it. The untouched receipt prints none, and its derived
  moved set names `review-harness` and not `memory-recall`. A monkeypatched derivation answering
  `["scripts/recall", "scripts/x"]` for memory-recall prints the clause ending `not its per-kit override`.
  Red when: a clause never fires alone, as the moved-home clause does not at `a8c03114cd`, where S11's first
  case prints no DEAD PROBE and its third prints three. The monkeypatched case observes S13, which is held.
  fixture: one receipt from one `apply --all`, edited in copies.
  cost: one `apply --all`, about 70 s on node d, PINNED 2026-12-23.
- **AC6** — When `python -B -c` imports the suite and passes `derive_guard_misses` the set
  `derive_apply_inputs` answers over this tree and the guard of the `govkit selftest` row of
  `tools/gate-legs.json`, the set is not empty and the answer is an empty list; and
  `check_selftest_guard_inputs` prints `guard coverage: <n> path(s) required, 0 uncovered` with `n` above 0.
  The answer names the uncovered path in three staged cases:
  - the guard without its `{prefix}/process-monitor/` row: `tools/process-monitor/`;
  - the guard without the exact row S18 adds for the flat source `tools/check-wiring.sh`: that path;
  - a registry copy gaining an entry whose `descriptor` names `tools/check-spec-tokens.py`, a file no
    guard row covers: that file.

  `python tools/run-gates/leg_factory.py --check` exits 0 on the tree.
  Red when: a kit added later, an adopter or a flat source that `apply` reads sits outside the guard, as the
  home directories and the flat sources do at `a8c03114cd`, or a guard row is typed into the manifest that its
  declaration does not carry.
  fixture: copies in memory of the guard and of the parsed registry, passed as arguments.
- **AC7** — When `python -c` runs S19's `ast` walk over `tools/govkit/`, it prints nothing. Over a scratch
  file that binds `descs` from `read_shipped_descriptors(r)` and holds `descs[eid]["home"]`,
  `descs[eid].get("home")`, `descs[eid][0]` and `desc, _src = descs[eid]`, it prints the first two lines
  alone.
  Red when: the walk flags the landed unpack or misses a misuse. It observes S19 and S20, which are held.
  fixture: one scratch `.py` file under `%TEMP%`.
- **AC8** — When `python -c` prints `derive_receipt_homes` for a receipt holding a `(govkit)` `attributes`
  row, an engine row of `review-harness` and a row of a kit gov has no descriptor for, the answer has no
  `(govkit)` key. `witness <t> checklist` over that target prints a scan line whose `no gov descriptor`
  clause names that kit and not `(govkit)`.
  Red when: govkit's synthesized row is named as a missing descriptor, as at `a8c03114cd`.
- **AC9** — When `python -c` prints `derive_receipt_homes` for a scratch target that holds
  `.claude/hooks/` and whose receipt places agent-cap's engine row `tools/hooks/agent-cap.js` at
  `.claude/hooks/agent-cap.js`, agent-cap's list holds `.claude/hooks`, the older layout a comment of
  `tools/hooks/kit.toml` records. For a receipt whose agent-cap row has no `source`, over a target holding
  `tools/hooks/`, the list holds `tools/hooks`. Unit 44's arm over AC5's untouched receipt prints no `home
  parity: <kit>` disagreement comparing `derive_rule_homes` with the receipt's engine pairs.
  Red when: an older layout's homes are recomputed from current rules, as at `a8c03114cd`, where the first
  list is empty.
- **AC10** — When `git grep -n -e "python -B" -- memory/builds/dFurnishedOrders/` runs after the close's
  RED-first rows are recorded, each arm S23 names has a row for each unit S23 gives it. The row names the
  arm, `-B` and the check its break targets.
  Red when: a RED is read from stale bytecode or from a neighbouring check.
  cost: observed at the close, after the main loop records the arms.
- **AC11** — When `python -c` calls `derive_receipt_homes` at prefix `tools` with a receipt placing
  review-harness's engine row `tools/workflows/unattended-unit.js` at `<target>/tools/unattended-unit.js`, it
  answers no home for that kit. For a receipt kit whose derived directory the target lacks, it answers an empty list.
  With either guard taken out of a scratch copy of the step, the matching case prints `tools` or the absent
  directory.
  Red when: a guard claimed as observed has no input that reaches it, as the prefix guard has none at
  `a8c03114cd`. The second case observes the half of S24 that is held.
- **AC12** — When `witness <t> checklist` runs over a receipt target whose `deploy.toml` under
  `.governance` holds each malformed shape in turn, each run exits 1 naming the file or the key, with
  no `Traceback`. The shapes are `prefix = 5`, `answers = "x"`, `kit = "x"`, `[kit]`
  `memory-recall = "x"`, `[kit.memory-recall]` `prefix = 5`, a table cut off mid-line, and a UTF-16
  encoding of a valid file. `python tools/govkit/govkit.py apply --target <t>` over the `kit = "x"`,
  `prefix = 5` and UTF-16 cases exits 2 naming the key or the file with no `Traceback`.
  Red when: a malformed descriptor reaches a dereference and stops with a traceback, as both `prefix` shapes
  and `answers` do at `a8c03114cd`, or the UTF-16 file goes unnamed. The two `kit` shapes and the cut-off
  table observe what S25 and S26 hold.
  fixture: scratch targets under `%TEMP%`, one per shape.

## 7. Gates

`govkit selftest` · `govkit selfcheck` · `govkit refusal join` · `govkit acceptance matrix` · `recall floor` · `recall floor arms` · `policy fixtures` · `measure-legs selftest` · `run-gates canary` · `run-gates gov canary` · `kickoff-manifest ratchet` · `python resolver (behaviour + inline parity + idiom ban)` · `kit epoch (shipped bytes move, the version moves)` · `lexicon naming predicates` · `memory hygiene` · `spec tokens (a spec's own names resolve)` · `adopt instructions selftest`

New arm: tools/govkit/selftest.py · covers AC3 AC4 AC5 AC6 AC8 AC9 AC11 AC12 · in `check_retired_args_step` the paths of two tracked registries, a leaked `GIT_DIR`, a `(govkit)` row, an older-layout receipt, a home at the prefix and the malformed shapes S25 leaves; in `check_receipt_home_parity` one clause per case; in `check_selftest_guard_inputs` the set of `derive_apply_inputs` over a cut guard and a grown registry; each staged by restoring the replaced line, and the leaked `GIT_DIR` by dropping the strip of `main`, after deleting `tools/govkit/__pycache__` and `tools/govkit/steps/__pycache__` and running Python with `-B` · none

The close also reads the `kickoff-manifest ratchet` leg on the prepared merge as AC2's observation.

## 8. Open questions

- **F1 — How many units do the minors take?** Options: (a) one; (b) two, this unit and unit 49.
  (b) passes M6's three clauses (§4 "Why two units"), and the halves build concurrently.
  RESOLVED (agent, 2026-10-27, delegated): (b), rung 1, BUILD-METHOD M4's two-unit clause. widens:
  none · relaxes: none
- **F2 — What does the `govkit selftest` guard cover (S17, S18)?** Options: (a) the derived read set,
  held by a standing check; (b) descriptors only, with the gap recorded in unit 44 §4. (b) leaves the
  confirmed gap open. (a) costs a wider selection (§4 "What the guard costs"), which no M3 veto
  prices. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the skeptic-judged first fixes of ids
  11 and 28 and the most feature-rich survivor. widens: none · relaxes: none
- **F3 — Where are the leaking variables stripped (S6 to S8)?** Options: (a) `os.environ` at the
  step's entry; (b) the inline block in govkit.py with `env=` passed from `git()`. (b) changes every
  govkit caller. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the skeptic-judged first fix of
  ids 3, 19, 24 and 30. Unit 45 built it, for every `GIT_` name (its §8 F5). widens: none · relaxes: none
- **F4 — How does `tracked=True` answer none (S4)?** Options: (a) `None`; (b) a `Refusal` subclass
  per case. RESOLVED (agent, 2026-10-27, delegated): (a), rung 3, the skeptic-judged first fix of ids
  2 and 31, and §4 "Alternatives rejected". Unit 41 built it (its §8 F7). widens: none · relaxes: none
- **F5 — Which binding line does a unit the spec audit promoted carry?** RESOLVED (agent,
  2026-10-27, delegated): `**Derived:**` naming `PLAY-dClosedLoop-2`, rung 3, the precedent
  `TOOL-dBoundRoles-39` §8 F1 records. widens: none · relaxes: none
- **F6 — How does this unit meet the units it lands on?** Units 40 to 47 are built. RESOLVED (agent,
  2026-10-27, delegated): each item is re-grounded on them and records what a landed unit already
  closed, rung 1, the brief's rule, as §2 does over `a8c03114cd`. widens: none · relaxes: none
- **F7 — What does a receipt kit answer when no row of it gives a home (S22)?** A row an older receipt
  wrote may carry no `source`, and no row the landed fixtures of `check_retired_args_step` plant carries one.
  Options: (a) the whole rule image, which is today's answer; (b) no home. (b) puts the suites `apply` withheld
  back into such a target's scan and reds unit 43 AC1. RESOLVED (agent, 2026-12-23, delegated): (a),
  rung 3, the survivor. options: (a) > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes:
  none
- **F8 — Where is the required set of the guard graded (S16)?** Options: (a) in `check_selftest_guard_inputs`,
  through one more derived set; (b) in an arm of its own, `check_selftest_guard_coverage`, with its own cover
  rule. (b) is a second check of one guard, beside `DEPL-dBlankedReceipt-4`'s, and a second spelling of the
  trip rule. The later units of this build that name (b)'s function read it as (a)'s set when they are
  re-grounded. RESOLVED (agent, 2026-12-23, delegated): (a), rung 3, the reuse of a landed seam. options: (a)
  > (b) · pick: (a) · admitted-by: principle.p18. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-27 · initial draft, the spec audit of the round-4 promotions' govkit, parity-arm,
  guard and ratchet minors batched: 21 MEDIUM and 5 LOW.
- rev-2 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullets mirroring TOOL-dFurnishedOrders-50, TOOL-dFurnishedOrders-52, promoted from the spec audit of the round-5 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-47-spec-audit-round1.md`); nothing else moved.
- rev-3 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-58, promoted from the spec audit of the round-6 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-50-spec-audit-round1.md`); nothing else moved.
- rev-4 · 2026-10-27 · §3 · the Edges block gains the **hands-off** bullet mirroring TOOL-dFurnishedOrders-61, promoted from the spec audit of the round-8 promotions (`memory/builds/dFurnishedOrders/reviews/2026-10-27-review-TOOL-dFurnishedOrders-59-spec-audit-round1.md`); nothing else moved.
- rev-5 · 2026-10-28 · §2 S3, S14, S17, S18 · §3 Edges · §4 "Why two units", Files touched · §6 AC6
  · re-grounded on TOOL-dWitnessedBar-11, by the cross-check record
  `build/2026-10-28-build-TOOL-dFurnishedOrders-1-parents-crosscheck.md`, row 124: the guard rows go
  on the `govkit selftest` `[[exempt_leg]]` row at `tools/govkit/registry.toml:439` and are rendered
  by `leg_factory.py --write`, a recorded hand edit standing in where it is not built, and Files
  touched gains the registry; S16's arm still reads the rendered manifest; nothing else moved.
- rev-6 · 2026-12-22 · §7 · the leg line gains `adopt instructions selftest`, whose guard the Files touched path `tools/govkit/registry.toml` trips; nothing else moved, by the brief 2026-12-22-prompt-TOOL-dFurnishedOrders-1-leg-lines.
- rev-7 · 2026-12-23 · §2 to §8, §10 · re-grounded on units 40 to 47 at `a8c03114cd`: each item reads held or left and no ledger owes an answer; S3 splits this pass's re-stamp from the close's; S4 owes the refusal the paths of its copies; S9 owes the `GIT_DIR` fixture; S10 to S12 owe one clause per case, with no second `apply`; S16 is one derived set inside `check_selftest_guard_inputs`; S19 and S20 keep the walk for the bound name alone; S22 keeps the rule image for a kit no row gives a home; S24 owes the prefix guard's case; S25 lands in `tools/govkit/upgrade_steps.py`, which Files touched gains; a pass moves no version line; F7 and F8 are new; by the brief 2026-12-23-prompt-TOOL-dFurnishedOrders-48-landed-arms.

## 10. Reuse audit

The seams extended, each read at `a8c03114cd`:

- `derive_tool_root` of `tools/govkit/govkit.py` for S4, and `load_toml` there for S25.
- `tools/govkit/upgrade_steps.py#target_context` for S25, whose refusal of a `kit` that is no table the new
  branches follow.
- `derive_receipt_homes` of the step for S21, S22 and S24, with `resolve_entry`, `read_shipped_descriptors` and
  `resolve_prefix_token` of `tools/govkit/govkit.py`. `resolve_kit_dir` there already reads a receipt row's
  `source` and `path` as the only record of a renamed kit directory.
- `check_retired_args_step`, `scan_home_parity` and `check_receipt_home_parity` of `tools/govkit/selftest.py` for
  S9 to S13.
- `check_selftest_guard_inputs` and `derive_guard_misses` there, with `resolve_selection`, `load_registry` and
  `canonical_ctx` of `tools/govkit/govkit.py`, for S14 to S18.
- C5 and `splitspecs` of `skills/session-kickoff/manifest-check.sh` for S1 and S2.

The guard check needs no new arm: `DEPL-dBlankedReceipt-4` landed it over the literal joins and the loaded
modules, and only the registry's own population is missing from what it is handed. For S19's walk no existing seam
fits, and it leaves no code. The recall probe, run again 2026-12-23, returned TOOL-aPacedTurnstile-12,
TOOL-aBlindedTrial-8, TOOL-aCollapsedScan-11 and the dRedressedBar round-1 review's M7, each a guard narrower
than its arms' reads that nothing derived. None disagrees with source.

Recall terms used: `python tools/memory-recall/query.py "which check holds a gate leg's guard to the
files its arms read" --terms "guard coverage gate-legs.json leg guard scoped bar selected registry
descriptor home derived snapshot"`
