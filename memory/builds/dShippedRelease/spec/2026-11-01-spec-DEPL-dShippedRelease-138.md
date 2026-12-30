# DEPL-dShippedRelease-138 — the round-4 spec audit's 41 MEDIUM and 10 LOW findings, one batch

**Status:** CLOSED · rev-12 · 2026-12-30 · node d · Tier-2 · base 04fefcde · streams deployer · order 36 · advances DEPL-dShippedRelease-32

**Derived:** PLAY-dClosedLoop-2

<!-- gen:spec-records -->

| Record | Kind | Also serves |
|---|---|---|
| [2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md](../build/2026-10-30-build-DEPL-dShippedRelease-1-agent-ledger.md) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-126-round4-disposal-return.md) | research | DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 |
| [2026-11-01-build-DEPL-dShippedRelease-133-token-fix-return.md](../build/2026-11-01-build-DEPL-dShippedRelease-133-token-fix-return.md) | research | DEPL-dShippedRelease-133 DEPL-dShippedRelease-128 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-106 |
| [2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv](../build/2026-12-26-build-DEPL-dShippedRelease-1-role-metrics.tsv) | log | DEPL-dShippedRelease-1 DEPL-dShippedRelease-2 DEPL-dShippedRelease-3 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-7 DEPL-dShippedRelease-8 DEPL-dShippedRelease-9 DEPL-dShippedRelease-10 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-13 DEPL-dShippedRelease-14 DEPL-dShippedRelease-15 DEPL-dShippedRelease-16 DEPL-dShippedRelease-17 DEPL-dShippedRelease-18 DEPL-dShippedRelease-19 DEPL-dShippedRelease-20 DEPL-dShippedRelease-21 DEPL-dShippedRelease-22 DEPL-dShippedRelease-23 DEPL-dShippedRelease-24 DEPL-dShippedRelease-25 DEPL-dShippedRelease-26 DEPL-dShippedRelease-27 DEPL-dShippedRelease-28 DEPL-dShippedRelease-29 DEPL-dShippedRelease-30 DEPL-dShippedRelease-31 DEPL-dShippedRelease-49 DEPL-dShippedRelease-50 DEPL-dShippedRelease-51 DEPL-dShippedRelease-52 DEPL-dShippedRelease-53 DEPL-dShippedRelease-54 DEPL-dShippedRelease-55 DEPL-dShippedRelease-56 DEPL-dShippedRelease-57 DEPL-dShippedRelease-58 DEPL-dShippedRelease-59 DEPL-dShippedRelease-60 DEPL-dShippedRelease-61 DEPL-dShippedRelease-62 DEPL-dShippedRelease-63 DEPL-dShippedRelease-64 DEPL-dShippedRelease-65 DEPL-dShippedRelease-66 DEPL-dShippedRelease-67 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-70 DEPL-dShippedRelease-71 DEPL-dShippedRelease-72 DEPL-dShippedRelease-73 DEPL-dShippedRelease-74 DEPL-dShippedRelease-75 DEPL-dShippedRelease-76 DEPL-dShippedRelease-77 DEPL-dShippedRelease-78 DEPL-dShippedRelease-79 DEPL-dShippedRelease-80 DEPL-dShippedRelease-81 DEPL-dShippedRelease-82 DEPL-dShippedRelease-83 DEPL-dShippedRelease-84 DEPL-dShippedRelease-85 DEPL-dShippedRelease-86 DEPL-dShippedRelease-87 DEPL-dShippedRelease-88 DEPL-dShippedRelease-89 DEPL-dShippedRelease-90 DEPL-dShippedRelease-91 DEPL-dShippedRelease-92 DEPL-dShippedRelease-93 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-96 DEPL-dShippedRelease-97 DEPL-dShippedRelease-98 DEPL-dShippedRelease-99 DEPL-dShippedRelease-100 DEPL-dShippedRelease-101 DEPL-dShippedRelease-102 DEPL-dShippedRelease-103 DEPL-dShippedRelease-104 DEPL-dShippedRelease-105 DEPL-dShippedRelease-106 DEPL-dShippedRelease-108 DEPL-dShippedRelease-109 DEPL-dShippedRelease-110 DEPL-dShippedRelease-111 DEPL-dShippedRelease-112 DEPL-dShippedRelease-113 DEPL-dShippedRelease-114 DEPL-dShippedRelease-115 DEPL-dShippedRelease-116 DEPL-dShippedRelease-117 DEPL-dShippedRelease-118 DEPL-dShippedRelease-119 DEPL-dShippedRelease-120 DEPL-dShippedRelease-121 DEPL-dShippedRelease-122 DEPL-dShippedRelease-123 DEPL-dShippedRelease-124 DEPL-dShippedRelease-125 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-131 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-134 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-140 DEPL-dShippedRelease-141 DEPL-dShippedRelease-142 DEPL-dShippedRelease-143 DEPL-dShippedRelease-144 DEPL-dShippedRelease-145 |
| [2026-12-30-build-DEPL-dShippedRelease-138-1-acceptance-ledger.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-1-acceptance-ledger.md) | log | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1342.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1342.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1343.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1343.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1344.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1344.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1345.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1345.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1346.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1346.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1347.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1347.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1348.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1348.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1349.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1349.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1350.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1350.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1351.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1351.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-deviation-1352.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-deviation-1352.md) | deviation | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-triage.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-triage.md) | research | — |
| [2026-12-30-build-DEPL-dShippedRelease-138-widen-81.md](../build/2026-12-30-build-DEPL-dShippedRelease-138-widen-81.md) | widen | — |
| [2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md](../prompts/2026-11-03-prompt-DEPL-dShippedRelease-1-parents-crosscheck.md) | research | DEPL-dShippedRelease-1 DEPL-dShippedRelease-4 DEPL-dShippedRelease-5 DEPL-dShippedRelease-6 DEPL-dShippedRelease-11 DEPL-dShippedRelease-12 DEPL-dShippedRelease-15 DEPL-dShippedRelease-30 DEPL-dShippedRelease-58 DEPL-dShippedRelease-68 DEPL-dShippedRelease-69 DEPL-dShippedRelease-78 DEPL-dShippedRelease-94 DEPL-dShippedRelease-95 DEPL-dShippedRelease-123 DEPL-dShippedRelease-125 DEPL-dShippedRelease-129 DEPL-dShippedRelease-144 |
| [2026-12-28-prompt-DEPL-dShippedRelease-138-1-prompt-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-138-1-prompt-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-138-2-spec-writer.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-138-2-spec-writer.md) | log | — |
| [2026-12-28-prompt-DEPL-dShippedRelease-138-spec-legs-brief.md](../prompts/2026-12-28-prompt-DEPL-dShippedRelease-138-spec-legs-brief.md) | journal | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-138-1-prompt-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-138-1-prompt-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-138-2-spec-writer.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-138-2-spec-writer.md) | log | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-138-build-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-138-build-brief.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-138-fold.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-138-fold.md) | research | — |
| [2026-12-30-prompt-DEPL-dShippedRelease-138-spec-legs-brief.md](../prompts/2026-12-30-prompt-DEPL-dShippedRelease-138-spec-legs-brief.md) | journal | — |
| [2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md](../reviews/2026-11-01-review-DEPL-dShippedRelease-126-spec-audit-round1.md) | spec-audit | DEPL-dShippedRelease-129 DEPL-dShippedRelease-130 DEPL-dShippedRelease-132 DEPL-dShippedRelease-133 DEPL-dShippedRelease-135 DEPL-dShippedRelease-136 DEPL-dShippedRelease-137 DEPL-dShippedRelease-134 DEPL-dShippedRelease-126 DEPL-dShippedRelease-127 DEPL-dShippedRelease-128 DEPL-dShippedRelease-131 |

<!-- /gen:spec-records -->

## 1. Goal

The round-4 spec audit, `reviews/2026-11-01-review-DEPL-dShippedRelease-108-spec-audit-round1.md`, confirmed 63 findings, and
DEPL-dShippedRelease-126 to -137 take its 3 blockers and 9 highs. This unit is BUILD-METHOD M4's batch of its 41
MEDIUM and 10 LOW by raw id, one scope item per id, in report order. They land on 30 units of the audited set and
the sets before it, so it repairs no unit in particular and builds last, order 36, above every unit in this build.
"Id" below means a round-4 report id, and a foreign scope id carries its unit.

Every id: M1 3, 25, 33; M2 7, 48, 63; M3 8; M4 9, 44, 59; M5 10, 26, 40; M6 11, 42; M7 12; M8 13; M9 14; M10 15, 50; M11 16; M12 17; M13 24; M14 31; M15 32, 64; M16 35; M17 36; M18 41; M19 45; M20 46; M21 52; M22 60; M23 61; M24 62; M25 65; M26 66; M27 68; M28 69; M29 70; M30 71; L1 19, 67; L2 20; L3 27; L4 28; L5 34; L6 37; L7 38; L8 47; L9 53.

## 2. Scope (IN)

- **S1** — id 3, M1, landing on unit 109 AC4. AC4 reads as an `ast` read: `check_review_field` and `test_report_names_landing` hold no `Reviewed range` string, in the style of unit 125 S7's walk. Observed by AC1.
- **S2** — id 25, M1, landing on units 109 and 113. The label's one site in `tools/loop/deploy_items.py` is DEPL-dShippedRelease-130's `render_landing_record`, a writer, and AC4 grades the two readers alone. Observed by AC1.
- **S3** — id 33, M1, landing on unit 109 S2. The label keeps its spelling, because unit 111's plant and the corpus spell it so, and a scratch copy reading the label inside `check_review_field` reds naming that function. Observed by AC1.
- **S4** — id 7, M2, landing on unit 123 S2 and unit 1 S7. `read_lease_epoch` has three answers: an integer, `None` for an absent ref, and a raise for a dead read, the three the landed `--lease status` of unit 95 S2 tells apart. S7's `already recorded` check runs first, so a re-walk with a dead remote exits 0 on a record that stands. Observed by AC2.
- **S5** — id 48, M2, landing on unit 123 S2, S5 and §4 "The honest path". An absent answer writes `record-epoch: -`. In S5 a `-` bound with a `handover-epoch` that is not `-` prints `forged · handover-epoch`, and with a field of `-` it takes unit 4 S11's path, §8 F2. Observed by AC2.
- **S6** — id 63, M2, landing on units 1, 53, 56 and 125 S26. An attended `--slug` landing with no lease ref writes its record, as TOOL-dPlacedRequest-15 S2's `fence — none` lets it push. Unit 1's `landing-written` and `landing-idempotent` and the record cases of units 53 and 56 run with no lease plant, and read through S4. Observed by AC2.
- **S7** — id 8, M3, landing on unit 118 S5, AC2 and unit 106 AC26. Unit 118 AC2 stops at the refusal, and its way-out clause moves to AC3 here, graded after the verb and its item both stand. Observed by AC3.
- **S8** — id 9, M4, landing on unit 121 S2, AC2. The two missing names are served by unit 121 S2: every row of `CASES` in `tools/govkit/steps/receipt_schema_5.py` is held to the rule, `refused-clean` (unit 62 AC1) and `install-from` (unit 25 AC4) among them, and no list of grading cases is kept. What is left is the order in the fixture note of unit 121 AC2, corrected here: `update-untagged` is the case of unit 62 AC2, so it stands from order 19 and not 33. The names are observed by AC4. The order is NOT OBSERVED: a correction of a record.
- **S9** — id 44, M4, landing on unit 121 S2, S3. Served by unit 121 S2: `CASES` is the population, so a case added later is graded the day it lands. The guard compares what each child was handed with what its case told it, and never asks what the case grades, so no row carries a class, and a case such as `update-fields` needs none. Observed by AC4.
- **S10** — id 59, M4, landing on unit 121 S3. Served by unit 121 S3: `--case env-grading` walks `CASES`, prints each name with its last observation, and stops with exit 1 at the first case that misses it, so the guard reads no list of names. Observed by AC4.
- **S11** — id 10, M5, landing on unit 125 S6. The no-byte-changed arm of `tools/unattended/unattended.sh#write_close_commit` joins S6's sites with the same two-way print, keeping its fallback arm. Observed by AC5.
- **S12** — id 26, M5, landing on unit 125 S6. The check 80 line of `tools/unattended/unattended.sh#verb_landed` that names the lander's `--land` joins S6's sites, and its pin in `tools/unattended/unattended.test.sh` joins S6's pin list, true where no loop kit resolves. Observed by AC5.
- **S13** — id 40, M5, landing on unit 125 AC4. AC4's shell clause takes the retired literal and not one sentence's wording: AC5 here stands in its place. Observed by AC5.
- **S14** — id 11, M6, landing on unit 125 S25. The row reads `code = 4`, `probe = { must_exist = "{kit}/ci/ci_emit.py" }`, `means = "ci-file-not-ours"`, `ok = true`. It holds no probe on `gov-bar.yml`, because the exit code discriminates and DEPL-dShippedRelease-120's row forbids that path. Observed by AC6.
- **S15** — id 42, M6, landing on unit 125 §4 and DEPL-dShippedRelease-120 S1. `check_outcome_states` gains exit-4 rows beside S1's, ACCEPTED with the kit's file present and REFUSED with it absent, and `check_outcome_probes`' agreement rule reads both blocks. Observed by AC6.
- **S16** — id 12, M7, landing on unit 125 §4. Its pass writes `tools/lib/remote_userinfo.py`, the inline carrier `tools/run-gates/receipt_fields.py` and `tools/govkit/govkit.py`, by unit 125 S41, S12 and S47, and its §3 hands-off bullet names them for its `--dispatch --writes`. The guards join over the three owes no leg unit 125 §7 omits. NOT OBSERVED: an estimate, and §4 "What an order-36 batch cannot reach" states why.
- **S17** — id 13, M8, landing on unit 125 S21, AC12. AC12 reads: `record-clean` with the workflows kit hidden exits 2 printing `no workflows kit` and writes no record, the path reaching `read_pin_range` first. Observed by AC7.
- **S18** — id 14, M9, landing on unit 124 S5 and unit 125 S22, S40. `ReleaseReadDead` on the exit-5 route ends `halted` and raises one `release-halted` under every `deploy.on-verify-fail`, `roll-forward` included. Observed by AC8.
- **S19** — id 15, M10, landing on unit 108 AC3. AC3 reads: `--deploy run <slug> --to-land` exits 0 with `item.deploy.land` unrun, and the walk's own step log holds no review step. Observed by AC9.
- **S20** — id 50, M10, landing on unit 108 §7. §7 gains a staged failing case moving the step ahead of the land item, so the walk stops with exit 1 on unit 80 S3's `absent`. Neither `read-landing` nor an `owed` run observes it, because each answers alike whether or not the step ran. Observed by AC9.
- **S21** — id 16, M11, landing on unit 113 S1, S4, unit 114's table and DEPL-dShippedRelease-135 S1. `blockers` must be null beside that unit's keys, anything else refuses, exit 2, and unit 114's table gains a row: `complete`, null, empty, `confirmed` above 0, `record-clean` refuses, 2, `review` kept. Observed by AC10.
- **S22** — id 17, M12, landing on unit 111 S3, §4 and units 113, 114. Unit 111 S1 keeps rendering every member of the closed set, since units 84 and 115 plant `CLEAN` reports no return can produce. Unit 14 AC6 and unit 90 AC3 leave unit 111's Supersedes, S3 reads that `--case review-clean` takes its `CLEAN` record from `record-clean` over a return, and AC1's 8-hex walk is observed through `review-range-spellings` (unit 109 AC3). Observed by AC11.
- **S23** — id 24, M13, landing on unit 116 S2, S3. `--facts -` reads `sys.stdin.buffer.read().decode("utf-8")`, the idiom of `tools/check-spec-tokens.py#print_legs_for`, and prints its line ascii-escaped. `read_report_facts` passes bytes, `input=blob` with no `text=`. Observed by AC12.
- **S24** — id 31, M14, landing on unit 124 S1. `read_release_refs` names its remote through the `remote_ladder_py` block, carried inline in `tools/integrations/release.py` with a parity row in `tools/lib/resolve-python.test.sh`, and its bound is `timeout=20`, the shape of `tools/govkit/govkit.py#resolve_measurer_currency`. A ladder refusal and a no-remote answer each raise `ReleaseReadDead`, the second printing `no remote`. Observed by AC13.
- **S25** — id 32, M15, landing on unit 125 S43. The lock is the landed `tools/unattended/lib-unattended.sh#write_dir_lock`: `mkdir`, `owner`, `until`, the `<lock>.break` guard and the health event, its stale test already an optional fifth argument, and `#remove_dir_lock` there releases it. What is left is the call, under the stem `late-landing`, and the caller's `pid`, `image` and `start` files in the lock. Observed by AC14.
- **S26** — id 64, M15, landing on unit 125 S43, AC32. `check_late_close_lock_stale <lock>`, S25's fifth argument, calls `tools/unattended/lib-unattended.sh#check_pid_alive` with the pid, the image and the start: `no` is stale, and `yes` and `unknown` are held. A lock with no `pid` is stale only past the family's two-minute age, and the guard admits one of two breakers. The landed default test does not serve: it breaks a lock past its `until` whoever holds it, and what follows here is a forced removal. Observed by AC14.
- **S27** — id 35, M16, landing on unit 125 S38, AC27 and units 116 S3, 109 S3. The `deploy items` leg's guard, on its `[[exempt_leg]]` row of `tools/govkit/registry.toml` (unit 1 F5), holds `{prefix}/loop/`, `{prefix}/workflows/review_replay.py`, `{prefix}/workflows/review_pin.py` and `{prefix}/lib/resolve_kit_dir.py`, §8 F4, and `{prefix}/workflows/replay_scorer.py`, where the door's parser, range and shape reads now live. Observed by AC15.
- **S28** — id 36, M17, landing on unit 117 §7 and AC3. AC3 stays a read run once by hand, and the first New arm reads an inline plant in `run_selftest`: the real shape line with its numbers, over a table of as many rows. Observed by AC16.
- **S29** — id 41, M18, landing on units 106 S44, AC24 and 125 S4 to S6. The `## Land` section keeps `--land`, the literal check 44 of `tools/unattended/check-unattended.sh` greps, in the one sentence S50 states, and unit 106's §3 edge carries that sentence, so its pass applies it at order 33. Observed by AC17.
- **S30** — id 45, M19, landing on unit 122 §5 and DEPL-dShippedRelease-126. A fixture with no `.governance/deploy.toml` and a minted kit with a `[[regenerate]]` row exits 0, since `mint` reads no `deploy`, and unit 122 §5's error line reads exit 2. Observed by AC18.
- **S31** — id 46, M20, landing on unit 122 S1, S3 and DEPL-dShippedRelease-120. `cmd_mint` accepts a non-zero exit only on a matched `ok = true` block reading `applies = "regenerate"`, and an exit 0 stands as it does today. Unit 120's row carries the key, and every other kit keeps `rc != 0`, §8 F3. DEPL-dShippedRelease-126's fixture row carries it too. Observed by AC19.
- **S32** — id 52, M21, landing on units 112, 106 S49, 110 and DEPL-dShippedRelease-130. Unit 112 §3 gains the hands-off to unit 106, because S1's `diff-review` refusal reaches S49's report, whose opening is unit 130 S1's. Unit 110's Supersedes reads with that binding. Observed by AC20.
- **S33** — id 60, M22, landing on unit 109 AC1, §5 and DEPL-dShippedRelease-132. AC1 gains a plant holding `<8hex>...<8hex>` and its 40-hex form, printing one pair, on the fold unit 132 S1 states. AC2 keeps genuinely different pairs. Observed by AC21.
- **S34** — id 61, M23, landing on units 116 S2, S3 and 109 S3. Each spawn carries `timeout=30`. For the `--facts` door a timeout, any non-zero exit or an unparseable line raises `ReportReadDead`. For `read_pin_range` the same holds where no refusal class is named, and a named class stays unit 125 S30's answer. The writer refuses, exit 2, printing `dispose — <sha8> · facts unreadable`, and the term holds, exit 3, printing `held · check_landing_review · dead probe`. `--facts` exits 2 on an unreadable or undecodable input. Observed by AC22.
- **S35** — id 62, M24, landing on unit 110 S2, §4 and unit 125 S21, S30, S31. `dispose-landing` on a refusing pin prints `dispose — <sha8> · pin refused · <class>`, exit 2, and on a dead read `dispose — <sha8> · dead probe`, exit 2, DEPL-dShippedRelease-131 S3 being the one exception. Unit 110's Supersedes reads "states this landing's range where the pin answers". Observed by AC23.
- **S36** — id 65, M25, landing on unit 125 S19, S35. `carry-forward` exits 2 printing `dead probe` on a SHA or region it cannot read, and `run_unlease` and `check_unleased` hold on it and write no terminal record. Observed by AC24.
- **S37** — id 66, M26, landing on unit 125 S39, S40. `read-current` failing on the post-retry read ends `halted` and raises one `release-halted`, because the swap's state is unknown. Observed by AC25.
- **S38** — id 68, M27, landing on unit 119 S2, §3, §4. S2 also reads a `+` of list literals and an `args=` keyword. The exclusion is a first element that is the literal `git`, or a name or starred name spelled `git`, and any other tool's argv stays listed. Observed by AC26.
- **S39** — id 69, M28, landing on unit 117 S1. The shape line is a whole line opening `review-shape kind=` at column one, and among several the last above the appendix heading is read, by unit 117 S1's `read_shape_confirmed` in `tools/workflows/replay_scorer.py`. Observed by AC27.
- **S40** — id 70, M29, landing on unit 113 S1, S3, S4. On a `review` already `disposed` the verb prints that value and exits 0, writing nothing. An existing `-landing-<sha8>.md` record is reused whatever its date. A dispose failure leaves no record behind and exits with that failure, `review` unchanged. Observed by AC28.
- **S41** — id 71, M30, landing on unit 125 AC26, AC31, AC32. Each criterion places its signal by a sentinel: a stub lander writes one and blocks on a second, the signal or second call goes only after it appears, and a stage hook sits at AC26's point. AC31 asserts the driver has exited and the run log holds `END`, with the stub child still alive, then released. Observed by AC29.
- **S42** — id 19, L1, landing on unit 119 AC2, AC3. `CENSUS_VERBS` stays `apply` there, AC3's red reads "the argv spelling of an `apply` spawn", and AC2's note reads that `offer.py`'s `update` spawn joins only at unit 106 S8. NOT OBSERVED: criteria text, and S43 observes the verb.
- **S43** — id 67, L1, landing on unit 106 S8, AC4. S8 and AC4 gain a planted `subprocess.run([py, gov, "update"])` and an `adopt` argv, each listed, so the widening is proved at its own unit. Observed by AC30.
- **S44** — id 20, L2, landing on unit 125 S36 and unit 123 S4. S36 names S4 as amended: `--lease released build <slug> --from <record-epoch>` prints the newest `released` epoch at or above it and exits 0, prints nothing and exits 1 on none, and exits 2 on a dead read. Observed by AC31.
- **S45** — id 27, L3, landing on unit 125 §4. Made there at its rev-5: its Evidence reads the anchored count of `^\[\[exempt_leg\]\]` in `tools/govkit/registry.toml`, and "The size crossing" reads its figure as measured at the audited rev, `--bump` recording the size as it stands. NOT OBSERVED: nothing computes on either number.
- **S46** — id 28, L4, landing on unit 120 §5. The risks line reads: `{kit}` is `<prefix>/<entry id>` in `target_context` unless the target's `[kit.<id>]` table names one, so the row holds only while the entry id is the kit's directory, and `mint`'s context reads the home. NOT OBSERVED: a record.
- **S47** — id 34, L5, landing on unit 113 S2, §10. `write_clean_record` calls `render_landing_record`, so unit 106 S49's report and the clean record share one opening, and unit 111's fixture renderer stays separate because it mirrors the harness. Observed by AC32.
- **S48** — id 37, L6, landing on unit 125 S26, §4 Inventory. `--lease epoch` is not minted, as unit 125 S26 says since its rev-5: `read_lease_epoch` calls the landed `tools/unattended/unattended.sh#print_lease_status` (unit 95 S2) and reads the sixth TAB field. What is left is that `lease — none · <tail>` is S4's absent answer, and that the act's exit 2 is its dead read. Observed by AC33.
  **Readers:** by name: READER NOT IN TREE, `--lease epoch` was specced and never built; by value: NO VALUE READERS, a grep of the set found unit 125 alone.
- **S49** — id 38, L7, landing on unit 119 §10, §4. §10 cites `tools/gate-lint/encoding_posture.py#SUBPROCESS_FNS` and `tools/govkit/selftest.py#_extract_git_argv`. `CENSUS_SPAWN_CALLS` is marked a copy of `SUBPROCESS_FNS`, because a kit imports no sibling. The selftest's reader stays, since it answers flags on git spawns and not a verb in an argv, and §4's table gains a `*splice` row. Observed by AC26.
- **S50** — id 47, L8, landing on unit 125 S6 and unit 106 S44. The Skill's line reads `` `--deploy land <slug>`, or the lander `--land`. Never with a hook-bypass flag. ``, its command span 46 bytes as the old one's is, since the render sits on its budget at `04fefcde5c` (PINNED). Observed by AC17.
- **S51** — id 53, L9, landing on unit 108 §4, §5. `help/deploy.md` states that the review step is fixed before `deploy.notify` and that a row's `position` no longer moves it. Observed by AC34.

## 3. Non-goals (OUT)

- A finding of a higher grade: units 126 to 137.
- Rewriting an audited spec's text: M4 forbids the fold, and each item names the sentence it restates.
- The audit's left-shift items: a gate is its own unit (BUILD-METHOD M2), and no clause of this build names one.

### Edges

- **consumes-from** `DEPL-dShippedRelease-1` — the text and code the batch repairs (ids 7, 48, 63)
- **consumes-from** `DEPL-dShippedRelease-25` — the case `install-from`, which AC4 reads (ids 9, 44)
- **consumes-from** `DEPL-dShippedRelease-53` — the record case the batch repairs (id 63)
- **consumes-from** `DEPL-dShippedRelease-56` — the record case the batch repairs (id 63)
- **consumes-from** `DEPL-dShippedRelease-62` — the case `refused-clean`, which AC4 reads, and the order of `update-untagged` (ids 9, 44, 59)
- **consumes-from** `DEPL-dShippedRelease-80` — S3's `absent`, which ids 15 and 50 stage
- **consumes-from** `DEPL-dShippedRelease-95` — `read_lease_epoch`, which ids 7 and 37 repair
- **consumes-from** `DEPL-dShippedRelease-106` — the text and code the batch repairs (ids 8, 19, 34, 41, 47, 52, 67); its S44 reads the Land sentence of this unit's S50
- **consumes-from** `DEPL-dShippedRelease-108` — the text and code the batch repairs (ids 15, 50, 53)
- **consumes-from** `DEPL-dShippedRelease-109` — the text and code the batch repairs (ids 3, 25, 33, 35, 60, 61)
- **consumes-from** `DEPL-dShippedRelease-110` — the text and code the batch repairs (ids 52, 62)
- **consumes-from** `DEPL-dShippedRelease-111` — the text and code the batch repairs (id 17)
- **consumes-from** `DEPL-dShippedRelease-112` — the binding, whose edge to unit 106 id 52 adds
- **consumes-from** `DEPL-dShippedRelease-113` — the text and code the batch repairs (ids 3, 13, 16, 17, 25, 33, 34, 70)
- **consumes-from** `DEPL-dShippedRelease-114` — the table, which ids 16 and 17 restate
- **consumes-from** `DEPL-dShippedRelease-116` — the text and code the batch repairs (ids 24, 35, 61)
- **consumes-from** `DEPL-dShippedRelease-117` — the text and code the batch repairs (ids 36, 69)
- **consumes-from** `DEPL-dShippedRelease-118` — AC2's way out, which id 8 grades here
- **consumes-from** `DEPL-dShippedRelease-119` — the text and code the batch repairs (ids 19, 38, 67, 68)
- **consumes-from** `DEPL-dShippedRelease-120` — the `code = 3` row, beside which ids 11, 28, 42 and 46 repair
- **consumes-from** `DEPL-dShippedRelease-121` — the rule over every row of `CASES` and its guard, which serve ids 9, 44 and 59
- **consumes-from** `DEPL-dShippedRelease-122` — the text and code the batch repairs (ids 45, 46)
- **consumes-from** `DEPL-dShippedRelease-123` — S2, S4 and S5, which ids 7, 20, 48 and 63 repair
- **consumes-from** `DEPL-dShippedRelease-124` — the text and code the batch repairs (ids 14, 31)
- **consumes-from** `DEPL-dShippedRelease-125` — the text and code the batch repairs (ids 10, 11, 12, 13, 14, 20, 26, 27, 32, 35, 37, 40, 41, 42, 47, 48, 62, 63, 64, 65, 66, 71); its pass writes the three paths id 12 names
- **consumes-from** `DEPL-dShippedRelease-126` — S2's dropped `deploy` read, on which ids 45 and 46 rest
- **consumes-from** `DEPL-dShippedRelease-130` — `render_landing_record`, which ids 3, 34 and 52 read
- **consumes-from** `DEPL-dShippedRelease-131` — S3's exception, beside which id 62 states every other refused pin
- **consumes-from** `DEPL-dShippedRelease-132` — the fold, whose AC1 plant id 60 adds
- **consumes-from** `DEPL-dShippedRelease-135` — S1's key table, which id 16 extends
- **consumes-from** `DEPL-dShippedRelease-140` — AC18's and AC19's cases, which that unit left to this one, whose home is `MINT_CASES` of `tools/govkit/matrix.py` and never `tools/integrations/ci/ci_emit.py`
- **hands-off** `DEPL-dShippedRelease-141` — S27, AC15 and §8 F4, which that unit restates (round-5 id 29)
- **hands-off** `DEPL-dShippedRelease-144` — AC1's and AC32's walks exclude `run_selftest` by name, the label one module constant, S24's carry already stands by unit 134's pass, and the batch restates the rest (round-5 ids 1, 2, 5, 11, 12, 16, 18, 22, 27, 28, 30, 31, 36, 38, 42, 43, 48)

## 4. Design

### Why one unit and not two

M4 admits two batches only when the minors split into two disjoint write sets by M6. The cut that passes clause 1
moves ids 14, 31 and 66 alone, whose writes are `tools/integrations/release.py`, `tools/integrations/release_fixture.py`,
`tools/lib/resolve-python.test.sh` and `help/release.md`. It fails clause 2: the other half writes
`tools/integrations/kit.toml` (S14, S31), the conf of the kit this half writes, and a descriptor `tools/govkit/govkit.py#selfcheck` grades against the
`tools/gate-legs.json` that half moves (S27). Any wider cut fails clause 2 as well:
`tools/govkit/harness_census.py` reads every tracked `.py` file as an acceptance input. The batch builds last, so a
second unit would buy three ids of concurrency.

### What an order-36 batch cannot reach

M4 forbids a fold, so a sentence a lower order needs rides that unit's §3 edge, and this item observes it. S16 and S29
are the two: unit 125's dispatch and unit 106's Land line each happen before this pass. S8 to S10 write no code, since
unit 121 serves them. Every other item repairs built code at this pass, and the builder re-reads it against source.

### What the census reads, added to unit 119 §4

| Plant | Arm | Listed |
|---|---|---|
| `run(base + ["apply"])` | S2, a `+` of list literals | yes |
| `run(args=[py, gov, "apply"])` | S2, `args=` | yes |
| `run([*git, "apply"])` | S2, a starred name spelled `git` | no |
| `run(["kubectl", "apply"])` | S2, any other tool's argv | yes |
| `run([*base, "apply"])` | S2, a `*splice` not spelled `git` | yes |

### Supersedes

Each scope item names the unit it lands on and the sentence it restates, and each audited unit's text stays as written. This spec is the correction, and a unit's ledger line for a superseded criterion points here.

### Evidence

Read at `04fefcde5c`.

- `git grep -n -F -- '--land --slug' -- tools/unattended/unattended.sh` prints one line of `#render_handoff_recipe` and the two of `#write_close_commit` there, and `git grep -n -F -- "the lander's --land"` prints the check 80 line of `#verb_landed` and its pin in `tools/unattended/unattended.test.sh`.
- Check 44 of `tools/unattended/check-unattended.sh` loops `"--prepare" "--land"` with `grep -qF` over the Land section, and `--deploy land` does not contain `--land`.
- `.claude/skills/unattended/SKILL.md` is 11629 bytes against its row of 11629 in `tools/template-size-limits.txt`, and its lander span is 46 bytes, PINNED at that sha, so S50's sentence adds none.
- `tools/govkit/matrix.py#check_outcome_probes`: every `ok = true` block needs a `must_exist`, and its pair loop compares two such blocks of one descriptor by path, keyed by no code.
- `tools/lib/resolve-python.test.sh` holds the `remote_ladder_py` row, and `tools/lib/resolve_remote.py`'s header says every consumer carries the block inline.
- `tools/unattended/lib-unattended.sh#check_pid_alive` answers `yes`, `no` or `unknown`, and its comment forbids a `no` manufactured from a dead probe.
- `ARMS_DECLARED` in `tools/workflows/review_replay.py` is 25 (PINNED at that sha) and compared exactly, `tools/workflows/replay_scorer.py` holds a count of its own that the same `--selftest` runs after it, and the comment above the leg's row in `tools/workflows/kit.toml` records that it reads inline fixtures only.
- A read-only walk of `git ls-files 'memory/**/reviews/*.md'` finds 437 `at=synth` shape lines opening `review-shape kind=` at column one and 1 not, the quote S39 anchors out, PINNED at that sha.
- `tools/check-spec-tokens.py#print_legs_for` reads stdin as bytes.

### Inventory

| Minted | Kind | Naming cell |
|---|---|---|
| `check_late_close_lock_stale` | function, `tools/unattended/unattended.sh` | `sh.function`, OK by `--suggest` at writing |
| `ReportReadDead` | exception, `tools/loop/deploy_items.py` | none |
| `applies` | `[[outcome]]` key | none |

### Files touched (estimate)

- `tools/loop/deploy_items.py`, `tools/loop/deploy_fixture.py`
- `tools/workflows/review_replay.py`, `tools/workflows/replay_scorer.py`
- `tools/unattended/unattended.sh`, `tools/unattended/unattended.test.sh`
- `tools/unattended/SKILL.template.md`, `.claude/skills/unattended/SKILL.md`
- `tools/unattended/VERBS.template.md`, `memory/guides/UNATTENDED-VERBS.md`
- `tools/govkit/govkit.py`, `tools/govkit/selftest.py`, `tools/govkit/harness_census.py`, `tools/govkit/matrix.py`
- `tools/integrations/kit.toml`, `tools/integrations/release.py`, `tools/integrations/release_fixture.py`
- `tools/lib/resolve-python.test.sh`
- `tools/govkit/registry.toml`, `tools/gate-legs.json`
- `help/deploy.md`, `help/release.md`

## 5. Production-readiness checklist

- security — S21 and S34 stop a dead door or a false return reading as a review, S25 and S26 keep a forced removal off a live worktree, and S4 to S6 keep a bare `-` from certifying a hand-over; the rest add no surface.
- perf / scale — S34's bound and S24's cost a landing nothing new, and each new read sits on a path that already runs once.
- error / empty / loading states — each item names its refused state, and its criterion plants it.
- observability — each state prints the line its item names.
- risks — a batch this wide meets moved code at its pass, since every unit it lands on is built first; each item is re-read against source at the pass.
- testing — the criteria of §6 and the arms of §7.
- migration — none. Every path is either new in this build or rewritten by a unit of it.
- user docs — `help/deploy.md` takes S51, and `help/release.md` S18, S24 and S37.

## 6. Acceptance criteria

- **AC1** — When `python -c` walks `deploy_items.py` by `ast`, `check_review_field` and `test_report_names_landing` hold no `Reviewed range` string, and `git grep -c 'Reviewed range' -- '*deploy_items.py'` prints one `path:count` line, its count 1; a scratch copy reading the label in `check_review_field` fails naming it.
  Red when: the term reads the label, or a respelled literal passes.
- **AC2** — When `python deploy_fixture.py --case engine-no-lease-ref` runs `--deploy record` on a slug with no lease ref, it writes `record-epoch<TAB>-`, `--deploy close` takes unit 4 S11's path, and a planted `handover-epoch: 3` over that bound prints `forged · handover-epoch`; with the remote killed a first record exits 2 and a re-walk exits 0.
  Red when: a legal landing stops the walk, or a bare field reads as a hand-over.
- **AC3** — When `python deploy_fixture.py --case review-unadjudicated-way-out` runs unit 118 AC2's `lgtm` refusal and then `dispose-with-reason`, `read-landing` prints `disposed · 1 finding(s)`.
  Red when: the refusal has no way out.
- **AC4** — When `GOVKIT_INSTALL_FROM=any-commit python receipt_schema_5.py --fixture --case env-grading` runs, it exits 0 and prints one `ok` line for each row of `CASES`, `refused-clean`, `install-from` and `rollback-prior` among them. When `python -c` imports that program, puts ahead of `CASES` a row `planted` whose child is given no environment, and calls `run_env_grading()`, it returns 1, and its one line reads `FAILED · planted` and says the child was handed `any-commit`.
  Red when: a grading case sits outside the guard, or a case whose child inherited the override passes it.
- **AC5** — When `git grep -n -F -e '--land --slug' -e "the lander's --land" -- tools/unattended/unattended.sh` runs at the close, every printed line sits in the no-loop-kit fallback arm of a site that also prints `--deploy land`; a scratch copy with one arm's condition cut reds naming that line.
  Red when: a line prints the lander's verb with `deploy_items.py` resolvable, which bypasses `run_deploy_land`.
- **AC6** — When `python -c` calls `check_outcome_states` for `integrations` exit 4 over its two states, the first is ACCEPTED and the second REFUSED, and `check_outcome_probes` reports no pair on that descriptor.
  Red when: the row spells exit 4's file and the agreement rule reds.
- **AC7** — When `python deploy_fixture.py --case record-clean-no-workflows-kit` hides the kit, `record-clean` exits 2 printing `no workflows kit`, and `git status --porcelain` lists no new record.
  Red when: `read_pin_range` raises a `LookupError` with unit 125 AC12 green.
- **AC8** — When `python release_fixture.py --case promote-down-dead-read` runs exit 5 with no verified SHA and a killed remote under `roll-forward`, it ends `halted` and raises one `release-halted`.
  Red when: a dead read on a down environment ends in a traceback.
- **AC9** — When `python deploy_fixture.py --case review-first-walk` runs `--deploy run <slug> --to-land`, it exits 0 with `item.deploy.land` unrun and no review step in the walk's log; with the step staged ahead of the land item the walk exits 1 on `absent`.
  Red when: the step runs ahead of the landing.
- **AC10** — When `python deploy_items.py record-clean <sha> <return.json>` runs on a return reading `blockers` 1, it exits 2 printing `blockers` and writes nothing.
  Red when: an adjudicated blocker reads as clean.
- **AC11** — When `python deploy_fixture.py --case review-clean` runs, its `CLEAN` record comes from `record-clean` over a return and `read-landing` prints `disposed · 0 finding(s)`; `git grep -n 'review-clean' -- '*deploy_fixture.py'` shows no `render_review_report` call in that case.
  Red when: one case has two sources.
- **AC12** — When `python review_replay.py --facts -` reads a report on stdin with `PYTHONIOENCODING` unset and `PYTHONUTF8=0`, it prints `table` `ok`, and `python -c` walking the file by `ast` finds no `sys.stdin.read` call.
  Red when: a default Windows node reads `no-appendix` for a report that has a table.
  fixture: the plant needs a node whose locale code page is not UTF-8, and the walk stands on any node.
- **AC13** — When `python release_fixture.py --case pick-never-fetched` runs on a clone whose remote is not named `origin`, the tick answers rows, and with no remote it prints `no remote` and runs no `promote`.
  Red when: a node with another remote name reads dead on every tick.
- **AC14** — When `python deploy_fixture.py --case engine-late-close-lock` plants a lock with no `pid` and a stale lock with two callers, the first holds, printing `late landing in flight`, under two minutes, and of the two callers exactly one proceeds; a recycled pid reads stale and an `unknown` reads held.
  Red when: a dead probe clears the removal of a live worktree, or a lock blocks a slug for ever.
- **AC15** — When `python -c` reads `tools/gate-legs.json`, the `deploy items` row's `guard` holds S27's paths, and a join of `tools/workflows/review_replay.py` against that row prints the leg.
  Red when: an edit to the door skips the only leg exercising its contract.
- **AC16** — When `python tools/workflows/review_replay.py --selftest` runs, its count equals `ARMS_DECLARED` and the plant holds the shape line of `memory/builds/dShippedRelease/reviews/2026-11-01-review-DEPL-dShippedRelease-79-spec-audit-round1.md` inline, reading no repo path.
  Red when: the arm reds or skips on an adopter.
- **AC17** — When `python -c` reads the `## Land` section of `tools/unattended/SKILL.template.md`, it holds `--prepare`, `--land` and `--deploy land`, ``git grep -n -F -- '--land --slug <slug>`' -- tools/unattended/SKILL.template.md`` prints nothing, and `bash tools/check-template-size.sh .claude/skills/unattended/SKILL.md` prints no `BUDGET WARN` line; a scratch copy with `--land` cut from the section fails check 44's `grep -qF`.
  Red when: the verb's move reds check 44, or the Skill crosses its budget.
- **AC18** — When `python tools/govkit/matrix.py --case mint-no-descriptor` runs `mint` on a fixture with no `.governance/deploy.toml` and a moved kit with a `[[regenerate]]` row, it exits 0.
  Red when: `mint` reads a file its own fixture does not hold.
- **AC19** — When `python tools/govkit/matrix.py --case mint-memory-tree-stop` stubs that kit's render to exit 3 in a gov clone, `mint` exits 1 printing `FAILED`, and `--case mint-moved-kit` still exits 0.
  Red when: a stop written for `[adopt]` moves a version over an unrendered doc.
  cost: a scratch clone under `%TEMP%`, a minute.
- **AC20** — When `python deploy_fixture.py --case review-stalled` answers `dispose-with-reason`, `python review_replay.py --facts <that report>` prints `kind` `diff-review`.
  Red when: the only exit from a held `pending` reads `no diff-review binding`.
- **AC21** — When `python review_replay.py --facts <plant>` reads an opening holding `<a8>...<b8>` and its 40-hex form, it prints one pair, and the 40-hex one.
  Red when: unit 109 AC1 plants no spelling a `set` of pairs splits.
- **AC22** — When `python deploy_fixture.py --case review-door-dead` stubs the door to exit 1 with no output, `dispose-landing` exits 2 printing `facts unreadable` and `--deploy close` exits 3 printing `dead probe` and no `forged`; a pin refusal still prints `pin refused`.
  Red when: a dead child reads as a forgery or a traceback.
- **AC23** — When `python deploy_fixture.py --case review-disposal-pin-refused` runs `dispose-landing` on a report stating a range with the pin refusing, it exits 2 printing `pin refused · linear-history`, and with the pin's spawn dead it prints `dead probe`.
  Red when: the writer has no answer where the term has one.
- **AC24** — When `python deploy_items.py carry-forward --slug fxLand --sha <absent>` runs, it exits 2 printing `dead probe`, and `run_unlease` then writes no tombstone.
  Red when: an unreadable read routes a spec run's lease to a tombstone no run can undo.
- **AC25** — When `python release_fixture.py --case promote-drop-after-write` runs exit 4, then retry exit 3, then a failing `read-current`, it ends `halted` and raises one `release-halted`.
  Red when: a failed read reads as stale and `deploy.on-verify-fail` is bypassed.
- **AC26** — When `python harness_census.py --selftest` runs, each row of §4's table and of unit 119 §4 reads as listed.
  Red when: `args=[...]` lands undeclared, or a `*git` argv owes a false declaration.
- **AC27** — When `python review_replay.py --facts <plant>` reads a body quoting a shape line with a digit, inside a sentence and in a table cell, above a real line, it prints the real line's `shape`.
  Red when: a quote gives the guard its value.
- **AC28** — When `python deploy_fixture.py --case record-clean-twice` runs the verb twice across a date move, one record stands and the field is unchanged; with `dispose-landing` stubbed to fail, the file is gone and the verb exits with that code.
  Red when: a re-run writes a sibling, or a failure leaves an orphan record.
- **AC29** — When `python deploy_fixture.py --case engine-late-close-term` runs, the signal follows the sentinel, the driver has exited with `END` in the run log, and the stub child is alive until the test releases it; `--case engine-late-close-twice` prints the contended branch's line.
  Red when: an arm passes without reaching the state it certifies.
- **AC30** — When `python harness_census.py --selftest` plants `subprocess.run([py, gov, "update"])` and an `adopt` argv under unit 106's `CENSUS_VERBS`, each is listed.
  Red when: the widening has no plant of its own.
- **AC31** — When `unattended.sh --lease released build fxLand --from <n>` runs, it prints an epoch and exits 0 on a record at or above `<n>`, prints nothing and exits 1 on none, and exits 2 with the remote killed.
  Red when: a verb's second form has no stated output.
- **AC32** — When `python -c` walks `deploy_items.py` by `ast`, `**Serves:**` appears in `render_landing_record` alone, and `write_clean_record` calls it.
  Red when: two writers spell one opening.
- **AC33** — When `git grep -c -- '--lease epoch' -- tools/unattended/unattended.sh` runs at the close it prints no line, and `read_lease_epoch` on `lease — none · <tail>` returns `None`.
  Red when: two acts answer one read, or a non-row answer reads as an epoch.
- **AC34** — When `grep -c 'position' deploy.md` runs in the `help` folder, it prints at least 1.
  Red when: a policy author reads a place the walk no longer honours.

## 7. Gates

`check-wiring self-test` · `verifier fan-out self-test` · `tier2-review self-test` · `unattended-build self-test` · `review-join self-test` · `recall floor` · `recall floor arms` · `run-gates canary` · `run-gates gov canary` · `measure-legs selftest` · `govkit selftest` · `lexicon naming predicates` · `govkit refusal join` · `govkit acceptance matrix` · `policy fixtures` · `unattended kit gate` · `unattended skill size` · `review-replay selftest` · `remote literals (kit code names no remote)` · `spec tokens (a spec's own names resolve)` · `memory hygiene` · `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)` · `scratch-guard self-test` · `spawn-guard self-test` · `adopt instructions selftest` · `integrations adapters` · `integrations release` · `runtime selftest` · `offer selftest` · `playbook render selftest` · `emitted ci self-test` · `run-gates adopter e2e`

New arm: tools/loop/deploy_fixture.py · covers AC2 AC3 AC7 AC9 AC11 AC14 AC20 AC22 AC23 AC28 AC29 · one planted case per criterion, its failing case each item's change cut out in turn · none

New arm: tools/loop/deploy_items.py · covers AC1 AC10 AC24 AC32 · the scratch copies, their failing case the walk reading a grep · none

New arm: tools/workflows/review_replay.py · covers AC12 AC16 AC21 AC27 · the inline plants, their failing case the first shape line read · `ARMS_DECLARED` rises by four

New arm: tools/govkit/matrix.py · covers AC6 · the two states, its failing case the presence term cut out · none

New arm: tools/govkit/harness_census.py · covers AC26 AC30 · one planted file per row, its failing case the `+` arm cut out · none

New arm: tools/govkit/matrix.py · covers AC18 AC19 · two entries of `MINT_CASES`, which a run with no argument takes too: `mint-no-descriptor`, its failing case a read of `.governance/deploy.toml` put back in `cmd_mint`, and `mint-memory-tree-stop`, its failing case `applies` unread · none

New arm: tools/integrations/release_fixture.py · covers AC8 AC13 AC25 · each plant, its failing case the raise left unrouted · none

New arm: tools/unattended/unattended.test.sh · covers AC5 AC31 · the sites and the act, their failing case one arm's condition cut · none

AC4 has no new arm, since unit 121's stand: `tools/govkit/selftest.py#check_receipt_source` reads the last observation of every
row of `CASES`, and `#check_case_env` there plants the cases that miss it. No arm calls `run_env_grading`, so its walk and
its stop are read by AC4 alone.

## 8. Open questions

- **F1 — One batch or two (§4)?** Options: (a) one unit; (b) two, by M6. (b)'s only clause-1 cut holds ids 14, 31 and 66,
  and it fails clause 2 on `tools/integrations/kit.toml`. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3.
  widens: none · relaxes: none
- **F2 — What does a `-` bound read at S5?** The report's three fixes differ: id 7 reads it as forged on a carry-forward
  landing, id 63 sends it to unit 4 S11's path, and id 48 admits either. Options: (a) forged always; (b) unit 4
  S11's path always; (c) the field decides, `-` taking S11's path and any other value forged. (a) refuses the legal
  attended landing unit 123's fence admits, and (b) lets a raw `handover-epoch` pass with nothing bounding it.
  RESOLVED (agent, 2026-11-01, delegated): (c), rung 1, the two criteria already written. widens: none · relaxes: none
- **F3 — Which non-zero exits may `mint` accept, S31?** Options: (a) list the kits with a regenerate row and an `ok`
  row, and rule on each; (b) `applies = "regenerate"` on the row that means it. (a) accepts memory-tree's
  `not-rendered-here` or needs a second list, so a version moves over an unrendered doc. RESOLVED (agent,
  2026-11-01, delegated): (b), rung 3, the report's second option, every other kit keeping today's `rc != 0`.
  widens: none · relaxes: none
- **F4 — The `deploy items` guard, S27?** Options: (a) the four exact paths; (b) `guard = []`. (b) avoids the join's
  cost on a spec touching these files, and costs a fixture suite on every bar; the class
  `held-suite-guard-misses-a-sibling-kit` prefers exact files. RESOLVED (agent, 2026-11-01, delegated): (a), rung 3.
  widens: none · relaxes: none

## 9. Revision log

- rev-1 · 2026-11-01 · initial draft, promoted from the 51 minors, one scope item per raw id of the round-4 spec audit.
- rev-2 · 2026-11-01 · §3 · the Edges gain the mirror of each edge the round-5 spec audit's promoted units declare toward this unit (units 140, 141, 144); the bullet to unit 144 carries the sentence this unit's own pass needs, because that batch builds last, and no other section moved.
- rev-3 · 2026-12-03 · §7 · the leg line gains `driver populations (verbs rowed, free-text verbs driven, conf keys defaulted)`, `scratch-guard self-test` and `spawn-guard self-test`, whose guards Files touched's `tools/unattended/unattended.sh` and `tools/workflows/review_replay.py` trip, as the spec-token checker named it at 7c685cecc, by the brief 2026-12-03-prompt-DEPL-dShippedRelease-1-spec-tokens-brief; nothing else moved.
- rev-4 · 2026-12-26 · §2 S4, S8, S11, S12, S23 to S27, S39, S45, S48 to S50, §4, §6 AC4, AC15, AC17, AC24 and AC31, §7, §10 · re-grounded on HEAD `04fefcde5c`: the lock family landed as `write_dir_lock`, which already takes a stale test, so S25 narrows to the call and S26 says why the default test does not serve, the lease read is the landed `--lease status`, unit 125 now makes S45's correction and half of S48's, the `deploy items` guard sits on a registry row and gains `replay_scorer.py`, where the door's reads moved, the Skill sits on its budget, so S50's sentence loses two bytes, `rollback-prior` joins the grading cases, fixture slugs are ones the driver admits, line citations become symbols, the leg line gains the leg `tools/govkit/registry.toml` trips, and the retired reuse lookup gives way to the scouts' records, by the brief 2026-12-26-prompt-DEPL-dShippedRelease-1-reground-brief.
- rev-5 · 2026-12-27 · §7 · the leg line gains `integrations adapters` and `integrations release`, whose guards Files touched trips since DEPL-dShippedRelease-15's kit, as the spec-token checker named it at 25a6a4b691, by the brief 2026-12-27-prompt-DEPL-dShippedRelease-94-spec-legs-brief; nothing else moved.
- rev-6 · 2026-12-28 · §7 · the leg line gains runtime selftest, whose guard Files touched trips since the merge of main, as the spec-token checker named it at 2231daf887, by the brief 2026-12-28-prompt-DEPL-dShippedRelease-138-spec-legs-brief; nothing else moved.
- rev-7 · 2026-12-29 · §7 · the leg line gains offer selftest, whose guard Files touched trips since DEPL-dShippedRelease-16's offer, as the spec-token checker named it at 0ad3e9c53d, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-119-spec-legs-brief; nothing else moved.
- rev-8 · 2026-12-29 · §7 · the leg line gains playbook render selftest, whose guard Files touched trips since DEPL-dShippedRelease-29's report, as the spec-token checker named it at 8b9ddfbb7b, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-18-spec-legs-brief; nothing else moved.
- rev-9 · 2026-12-29 · §7 · the leg line gains emitted ci self-test, whose guard Files touched trips since DEPL-dShippedRelease-8's kit folder, as the spec-token checker named it at 06a098f866, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-54-spec-legs-brief; nothing else moved.
- rev-10 · 2026-12-29 · §7 · the leg line gains run-gates adopter e2e, whose guard Files touched trips since DEPL-dShippedRelease-54 widened it, as the spec-token checker named it at 172e7bb6d8, by the brief 2026-12-29-prompt-DEPL-dShippedRelease-57-spec-legs-brief; nothing else moved.
- rev-11 · 2026-12-30 · §2 S8 to S10, §3's edges to units 25, 62 and 121, §4 Why one unit, What an order-36 batch cannot reach, Inventory and Files touched, §6 AC4, §7's arm lines · unit 121 holds every row of `CASES` to the rule in place of a list, by its record 2026-12-29-build-DEPL-dShippedRelease-121-deviation-1153, so ids 9, 44 and 59 are served there but for the order id 9 corrects, which S8 states; the `env` column is not minted, `tools/govkit/steps/receipt_schema_5.py` leaves the write set, and AC4 reads what `run_env_grading` prints at e5c9f664b3 and a planted case it stops at; by the brief 2026-12-30-prompt-DEPL-dShippedRelease-128-spec-legs-brief. No status, label or number moved.
- rev-12 · 2026-12-30 · §3's edge to unit 140, §4 Files touched, §6 AC18 and AC19, §7's arm line for the two · their commands are spelled on `tools/govkit/matrix.py` by `--case`, whose `MINT_CASES` is the home of every case of `mint` and to which unit 140 left `mint-no-descriptor` and `mint-memory-tree-stop`; the arm line names both, with the failing case AC18 states; the emitter leaves the write set, since no other item writes it, and the leg line stands, since `tools/integrations/kit.toml` still trips each leg the emitter did; read at 1797a98cb9, by the brief 2026-12-30-prompt-DEPL-dShippedRelease-138-spec-legs-brief. No status, scope item, label or number moved.

## 10. Reuse audit

The seams extended are named per item by the report's fixes, each a seam of the unit it lands on.
The scouts' records, `2026-10-30-build-DEPL-dShippedRelease-1-reuse-scout-a.md`,
`2026-10-30-build-DEPL-dShippedRelease-3-reuse-scout-c.md` and
`2026-10-30-build-DEPL-dShippedRelease-7-reuse-scout-d.md` among them, name no second home for any item, so no existing seam fits outside the units.
`tools/unattended/lib-unattended.sh#write_dir_lock` and `#check_pid_alive` there,
`tools/govkit/matrix.py#check_outcome_probes` and the `remote_ladder_py` block are read from source, which no
record names. The recall probe surfaced unit 116, unit 125 and TOOL-dPlacedRequest-37, which agree with
this reading.

Recall terms used:
`python tools/memory-recall/query.py "which minors repair the review door the release retry and the late close lock" --terms "facts door spawn timeout record-clean carry-forward lock check_pid_alive remote ladder census argv land verb"`
