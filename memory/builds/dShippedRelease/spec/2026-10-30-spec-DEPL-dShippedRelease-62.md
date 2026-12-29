# DEPL-dShippedRelease-62 — the `release-tag` refusal runs before the first write, on `apply` and on `update`

**Status:** CLOSED · rev-5 · 2026-12-26 · node d · Tier-2 · base 04fefcde · streams deployer · order 19 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-138 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-29-build-DEPL-dShippedRelease-62-1-acceptance-ledger.md](../build/2026-12-29-build-DEPL-dShippedRelease-62-1-acceptance-ledger.md) | log | — |
| [2026-12-29-build-DEPL-dShippedRelease-62-deviation-1108.md](../build/2026-12-29-build-DEPL-dShippedRelease-62-deviation-1108.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-62-deviation-1109.md](../build/2026-12-29-build-DEPL-dShippedRelease-62-deviation-1109.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-62-deviation-1110.md](../build/2026-12-29-build-DEPL-dShippedRelease-62-deviation-1110.md) | deviation | — |
| [2026-12-29-build-DEPL-dShippedRelease-62-deviation-1111.md](../build/2026-12-29-build-DEPL-dShippedRelease-62-deviation-1111.md) | deviation | — |
| [2026-12-26-prompt-DEPL-dShippedRelease-62-1-spec-writer.md](../prompts/2026-12-26-prompt-DEPL-dShippedRelease-62-1-spec-writer.md) | log | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-62-build-brief.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-62-build-brief.md) | research | — |
| [2026-12-29-prompt-DEPL-dShippedRelease-62-fold.md](../prompts/2026-12-29-prompt-DEPL-dShippedRelease-62-fold.md) | research | — |
| [2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md](../reviews/2026-10-30-review-DEPL-dShippedRelease-49-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-53 DEPL-dShippedRelease-56 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-60 DEPL-dShippedRelease-73 DEPL-dShippedRelease-55 DEPL-dShippedRelease-77 DEPL-dShippedRelease-61 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-76 DEPL-dShippedRelease-75 DEPL-dShippedRelease-67 DEPL-dShippedRelease-54 DEPL-dShippedRelease-57 DEPL-dShippedRelease-74 DEPL-dShippedRelease-78 |

<!-- /gen:spec-records -->

## 1. Goal

Close finding id 91 of `reviews/2026-10-30-review-DEPL-dShippedRelease-1-spec-audit-round1.md`,
HIGH, item H7. Unit 25 S2 puts the fields in `derive_receipt_fields` at the writers,
`tools/govkit/govkit.py#_cmd_apply`'s envelope among them, and S3 names no earlier pass, so a refused install exits 2
with kit files written and staged and no `install.json`, the half-installed shape the comment
"CONTAINMENT, HOISTED" in `_cmd_apply` records as reproduced. S3 says "refuses the install" while S2 also writes on `update`,
and no sentence rules on an `update` from an untagged commit.

## 2. Scope (IN)

- **S1** — The pass. `check_install_from(root, target, rev)` in `tools/govkit/govkit.py` runs in
  `_cmd_apply`'s pre-write containment pass, beside `validate_gate_runner`, ahead of the BASELINE
  and of any write. It raises `Refusal` under `release-tag` when no tag sits at `rev` and some
  `gov/v*` tag exists, naming the newest. It reads the tag list first and the policy, through
  DEPL-dShippedRelease-61's `read_install_from`, only where a tag exists and none sits at `rev`, so a gov
  with no release cut reads no target policy at all, and a target with no commit reads the default
  (DEPL-dShippedRelease-25 F8). Observed by AC1.
- **S2** — `update`. `_cmd_update` runs the same check on the commit `--to` resolves to, before its first
  write. Gov's own tree does not reach it: source mode (TOOL-dSafePassage-8) resolves its own `--to` and
  returns from its branch above, the one `tools/govkit/govkit.py#test_source_target` opens. Observed by AC2.
- **S3** — `derive_receipt_fields` keeps the values and holds no refusal, so a writer never decides
  after a write. Observed by AC1.

## 3. Non-goals (OUT)

- The override: DEPL-dShippedRelease-61.
- Which tags exist on a remote: review id 93, in the minors batch.

### Edges

- **consumes-from** `DEPL-dShippedRelease-25` — S2's writers and S3's rule, which this unit moves ahead of them
- **consumes-from** `DEPL-dShippedRelease-61` — `read_install_from`, the read this check calls
- **hands-off** `DEPL-dShippedRelease-99` — S3's rule, which that unit keeps by recording `null` (review id 93)
- **hands-off** `DEPL-dShippedRelease-101` — S2's exemption, which that unit keys on the target (review id 35)
- **hands-off** `DEPL-dShippedRelease-104` — the verb list of S1 to S3, which that unit completes (review id 94)
- **hands-off** `DEPL-dShippedRelease-106` — the text and code which the round-2 minors batch repairs (review ids 26, 42, 62, 77)
- **hands-off** `DEPL-dShippedRelease-125` — the text and code which the round-3 minors batch repairs (round-3 ids 19)
- **hands-off** `DEPL-dShippedRelease-138` — the text and code the batch repairs (round-4 ids 9, 44, 59)

## 4. Design

### Evidence

- `tools/govkit/govkit.py#_cmd_apply` records the hoist and its reason in the comment "CONTAINMENT, HOISTED", and calls `validate_gate_runner` just above it; its `finally` in `cmd_apply` releases the write lock a refusal there leaves.
- The envelope is written after the files land, under the receipt written ahead of CONFIGURE (report id 91).
- No `gov/v*` tag exists at `04fefcde5c` and nothing reads `install.from`, so no run refuses today.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `check_install_from` | function, `tools/govkit/govkit.py` | `py.function`, OK by `--suggest` at writing |

### Files touched (estimate)

- `tools/govkit/govkit.py`: S1, S2, S3
- `tools/govkit/selftest.py`: the cases of §6
- `tools/govkit/steps/receipt_schema_5.py`: the three `--case` rows, DEPL-dShippedRelease-25's fixture module
- `help/upgrade-steps.md`: the sentence §5 names

## 5. Production-readiness checklist

- security — N/A — no new write path, stored-content class, outbound call or automation surface.
- perf / scale — N/A — a read or a compare on a path that already runs once per landing.
- error / empty / loading states — a refusal leaves the target's tree as it found it; AC1 reads
  that.
- observability — each state prints the line §2 names, on green and red.
- risks — the stated repair is the unit's only change; a wrong reading reds at its own fixture.
- testing — the criteria of §6 and the arm of §7.
- migration — N/A — no receipt moves; the refusal fires before any write.
- user docs — the sentence DEPL-dShippedRelease-25 S13 adds to `help/upgrade-steps.md` on what
  `install.from` does gains `update`.

## 6. Acceptance criteria

- **AC1** — When `python receipt_schema_5.py --fixture --case refused-clean` runs `apply` at an
  untagged commit with a tag elsewhere, it exits 2 and `git status --porcelain` in the target prints
  nothing new.
  Red when: the refusal fires after LAND, so a half-installed tree remains.
- **AC2** — When `--case update-untagged` runs `update --to <untagged>` under `release-tag`, it
  exits 2 naming the tag and the target's receipt keeps its bytes; `update --to <tag>` exits 0.
  Red when: an `update` writes `any-commit` under a `release-tag` policy.
- **AC3** — When `--case source-update` runs gov's source-mode update at an untagged commit, it
  exits 0.
  Red when: gov's own first update reds on the first tag.

## 7. Gates

`recall floor arms` · `govkit selftest` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `spec tokens (a spec's own names resolve)` · `memory hygiene`

New arm: tools/govkit/selftest.py · covers AC1 AC2 AC3 · the three cases, their failing case the check moved back to the writer · none

## 8. Open questions

- **F1 — What does `update` from an untagged commit do under `release-tag`?** Options: (a) the same
  refusal, before its first write; (b) write `any-commit` and print. (b) leaves the policy true for
  `apply` and false for the verb an adopter runs every release. RESOLVED (agent, 2026-10-30,
  delegated): (a), rung 3. widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-10-30 · initial draft, promoted from review id 91 (HIGH, item H7) of the round-1 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-2 spec audit's promoted units declare toward this unit (units 99, 101, 104, 106); no scope, design or criterion moved.
- rev-3 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-3 spec audit's promoted units declare toward this unit (units 125); no scope, design or criterion moved.
- rev-4 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-4 spec audit's promoted units declare toward this unit (units 138); no scope, design or criterion moved.
- rev-5 · 2026-12-26 · §1, §2 S1 and S2, §4, §5, §10 · re-grounded on HEAD `04fefcde5c`: the citations become symbols, source mode takes a `--to` and returns from its own branch of `_cmd_update`, so S2 states the place and not the flag, S1 reads the tag list before the policy, and `help/upgrade-steps.md` joins the write set, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.

## 10. Reuse audit

The seam extended is DEPL-dShippedRelease-25's S3 read, at the pass `_cmd_apply` already hoists
refusals to in `tools/govkit/govkit.py`. The scout's record,
`2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md`, names no install refusal, no existing seam of
that kind has landed at `04fefcde5c`, and `validate_gate_runner`'s sibling comment names the rule. The recall probe surfaced report items H6
and H7, which agree with this reading.

Recall terms used:
`python tools/memory-recall/query.py "where does an install refusal sit so that no file is written first" --terms "install.from release-tag refusal pre-write containment apply update receipt tag untagged harness"`
